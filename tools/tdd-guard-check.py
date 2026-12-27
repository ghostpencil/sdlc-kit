#!/usr/bin/env python
"""Re-runnable proof for templates/tdd-guard.template.sh.

Two passes, and the second is the point:

  1. a unit pass driving every state transition of both guards, using payload shapes
     measured on the bench (FEATURE_PLAN.md 31.7) rather than invented ones;
  2. a mutation pass that breaks the guard — one mutation per known regression, the
     count derived from the MUTATIONS list at run time, never stated here (a hardcoded
     count is the part that goes stale) — and requires the unit pass to notice each
     one. A suite that survives its own mutations is not testing the thing it claims
     to (invariant 13).

The mutation pass is TARGETED. unit() is one linear scenario - the readable shape for a
proof - and every mutation used to pay the whole prefix of guard calls up to its first
failing check (mean 79 s solo, measured 2026-10-24). The scenario is marked into
segments at the points where it already starts over (a reset_state or a fresh Bench);
the ordinary unit pass traces, per segment, which guard lines its calls executed; and
a mutation first runs only the segments that execute the lines it changed. A segment
that is not selected still has its Python run, but no guard call and no check - the
`seg()` marker flips the benches into no-ops - so the full suite's order and text are
untouched. If no targeted segment fails, the whole suite runs exactly as before:
targeting can only find a failing check sooner, never miss one.

Kit-development artifact: lives at the root, never ships inside sdlc-kit/ (invariant 12).
Run from anywhere:  python tools/tdd-guard-check.py
"""
import bisect, concurrent.futures, difflib, io, json, os, re, shutil, stat, subprocess, sys, tempfile, time, traceback

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = time.perf_counter()


def stamp():
    """Wall clock plus time since the run began, on every progress line: a log that
    carries no times cannot say how long a pass took or when it will finish."""
    return "[%s +%6.1fs]" % (time.strftime("%H:%M:%S"), time.perf_counter() - START)


TPL = os.path.join(REPO, "sdlc-kit", "templates", "tdd-guard.template.sh")
JTPL = os.path.join(REPO, "sdlc-kit", "templates", "tdd-guard.template.json")
COSMETIC = os.path.join(REPO, "sdlc-kit", "templates", "sdlc-cosmetic.template.py")
RECIPES = os.path.join(REPO, "sdlc-kit", "reference", "GATE_RECIPES.md")


def rmtree(path):
    """shutil.rmtree that also removes a bench's git objects. Windows git writes them
    read-only, and rmtree(ignore_errors=True) skipped them without a word: by
    2026-10-21 the suites had left 19,211 bench directories in the temp dir. So a
    second pass clears the read-only bit on whatever survived and deletes again."""
    shutil.rmtree(path, ignore_errors=True)
    if os.path.isdir(path):
        for root, _, files in os.walk(path):
            for f in files:
                try:
                    os.chmod(os.path.join(root, f), stat.S_IWRITE)
                except OSError:
                    pass
        shutil.rmtree(path, ignore_errors=True)


def recipe_pattern_rows():
    """The recipe's per-language (TEST_PATH_PATTERN, TEST_CMD_PATTERN) table, as setup
    reads it: every row whose two pattern cells are code spans, markdown's `\\|` unescaped."""
    rows, inside = [], False
    for line in io.open(RECIPES, encoding="utf-8"):
        if line.startswith("| Language | `{{TEST_PATH_PATTERN}}`"):
            inside = True
            continue
        if inside and not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if inside and len(cells) == 3 and cells[1].startswith("`"):
            rows.append([cells[0]] + [c.strip("`").replace("\\|", "|") for c in cells[1:]])
    return rows


def sh_parses(guard_src, tpp, tcp, where, exempt="tools/*"):
    """Instantiate the guard with these patterns and ask sh -n whether it parses."""
    body = guard_src
    for k, v in (("{{TEST_PATH_PATTERN}}", tpp), ("{{TEST_CMD_PATTERN}}", tcp),
                 ("{{SOURCE_GLOB}}", "*.x"), ("{{GUARD_EXEMPT_PATTERN}}", exempt),
                 ("{{TEST_REPORT_PATTERN}}", "FAIL")):
        body = body.replace(k, v)
    f = os.path.join(where, "parse-probe.sh")
    io.open(f, "w", encoding="utf-8", newline="\n").write(body)
    return subprocess.run([shutil.which("sh") or "sh", "-n", f], stdin=subprocess.DEVNULL,
                          capture_output=True).returncode == 0


def guarded(label, default, fn, *a, **kw):
    """Run one pass; an unexpected exception REPORTS and the run continues.

    A crash used to end the run where it happened, and every case after it never ran -
    and never printed, so the loss did not show up in the output at all. That is how
    tools/skill-ledger-check.py silently lost three cases for six releases
    (FEATURE_PLAN.md 75; the rule is 75.7 ruling 3, generalized to all six suites).
    Correctness failures still fail; what they may no longer do is delete the coverage
    that follows them. `default` is what the caller unpacks when the pass crashed, and
    guarded.crashed carries the run's exit code obligation.
    """
    try:
        return fn(*a, **kw)
    except Exception:
        traceback.print_exc()
        print("CRASHED  %s  <-- pass did not complete; its remaining cases did not run"
              % label)
        guarded.crashed.append(label)
        return default


guarded.crashed = []


def _dir_of(exe):
    p = shutil.which(exe)
    return os.path.dirname(p) if p else None


# The guard picks its JSON parser at run time, so the suite has to run under a PATH that
# offers exactly one of them - otherwise whichever is found first is the only dialect
# ever tested, and the other ships unproven.
SHELL_DIR = _dir_of("sh")
PARSER_DIRS = {"python": _dir_of("python") or _dir_of("python3"), "node": _dir_of("node")}


def parser_path(name):
    """PATH exposing the shell utilities plus exactly one JSON parser."""
    parts = [d for d in (SHELL_DIR, PARSER_DIRS.get(name)) if d]
    return os.pathsep.join(parts)

# Instantiated for a Python project, using the recipe's own per-language row.
VALUES = {
    "{{TEST_PATH_PATTERN}}": "tests/*|test_*.py|*_test.py",
    "{{SOURCE_GLOB}}": "*.py",
    "{{TEST_CMD_PATTERN}}": "*pytest*",
    "{{TEST_REPORT_PATTERN}}": "=+ (FAILURES|ERRORS) =+",
    "{{GUARD_EXEMPT_PATTERN}}": "tools/*|*.config.*",
}
SID = "session-one"
# pytest's own report header (FEATURE_PLAN.md 84.8).
REPORT = "=================================== FAILURES ===================================\n"


# Every traced line names its line number and its script's $0. A Bench call runs the
# guard directly, so every line is the guard's; a launcher call adds the launcher's own
# lines, whose $0 is the bare `sh` it runs as - the guard's is its path, in whichever
# flavour and separator the caller used, which is why the test is only "not `sh`".
PS4 = "+L${LINENO}@${0##*/} "
TRACE_RE = re.compile(rb"^\++L(\d+)@(?!sh )", re.M)


class Coverage:
    """What one unit() run executed: segment names in visit order (with whether the
    segment always runs) and, per segment, the guard lines its calls reached."""

    def __init__(self):
        self.order = []
        self.lines = {}


class Control:
    """One unit() run's segment switch and coverage sink, shared by its benches.
    `segments` is the set of segment names to run (None: all); `cov` a Coverage to
    fill, or None. A segment that is not selected leaves `active` False: Bench.run and
    run_sh return without calling the guard, check() records nothing."""

    def __init__(self, segments=None, cov=None):
        self.want = segments
        self.cov = cov
        self.cur = None
        self.active = True

    def enter(self, name, always=False):
        self.cur = name
        self.active = always or self.want is None or name in self.want
        if self.cov is not None and name not in dict(self.cov.order):
            self.cov.order.append((name, always))

    def any_of(self, prefix):
        """Whether any selected segment's name starts with `prefix` - a fixture shared
        by a family of segments (the detector's git repository) is built if one of
        them runs, and its git calls are skipped when none does."""
        return self.want is None or any(n.startswith(prefix) for n in self.want)

    def feed(self, err):
        if self.cov is None:
            return
        got = self.cov.lines.setdefault(self.cur, set())
        for m in TRACE_RE.finditer(err or b""):
            got.add(int(m.group(1)))


def owners(lines):
    """For each line of a POSIX sh script, the line of the command that owns it. A
    line inside a multi-line quoted string, a heredoc body, or after a backslash
    continuation belongs to the line where that construct began - which is the line
    the trace reports for it. So a mutation to the parser source, held in a
    single-quoted shell string, is a change to the assignment that opens it."""
    own = list(range(1, len(lines) + 1))
    state = None          # None, "'" or '"': the quote open at the end of a line
    start = None          # where the open construct began
    heredoc = None        # the terminator word while inside a heredoc body
    pending = []
    cont = False          # the previous line ended with a backslash
    for i, line in enumerate(lines, 1):
        if heredoc is not None:
            own[i - 1] = start
            if line.strip() == heredoc:
                heredoc = None
                start = None
            continue
        if state is not None or cont:
            own[i - 1] = start
        else:
            start = i
        cont = False
        j = 0
        while j < len(line):
            ch = line[j]
            if state is None:
                if ch == "#" and (j == 0 or line[j - 1] in " \t;("):
                    break
                if ch == "'":
                    state = "'"
                elif ch == '"':
                    state = '"'
                elif ch == "\\":
                    j += 1
                elif line.startswith("<<", j):
                    m = re.match(r"<<-?\s*'?([A-Za-z_][A-Za-z0-9_]*)'?", line[j:])
                    if m:
                        pending.append(m.group(1))
                        j += m.end() - 1
            elif state == "'":
                if ch == "'":
                    state = None
            else:
                if ch == "\\":
                    j += 1
                elif ch == '"':
                    state = None
            j += 1
        body = line.rstrip("\r\n")
        if state is None and body.endswith("\\") and not body.endswith("\\\\"):
            cont = True
        if state is None and not cont and pending:
            heredoc = pending[0]
            pending = []
        if state is None and not cont and heredoc is None:
            start = None
    return own


def changed_lines(src, mutated, own):
    """The lines of the unmutated guard a mutation touches, each mapped to the command
    that owns it. An insertion touches both of its neighbours."""
    a, m = src.splitlines(), mutated.splitlines()
    out = set()
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, m, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        touched = range(i1 + 1, i2 + 1) if i2 > i1 else (i1, i1 + 1)
        for l in touched:
            l = min(max(l, 1), len(own))
            out.add(own[l - 1])
    return out


class Bench:
    path = None  # when set, the PATH every guard invocation runs under
    ctl = None   # the unit() run's Control: segment switch and coverage sink

    def __init__(self, base, guard_src):
        self.root = os.path.join(base, "proj")
        self.state = os.path.join(self.root, ".git", "sdlc-tdd")
        self.guard = os.path.join(self.root, ".github", "hooks", "sdlc-tdd-guard.sh")
        os.makedirs(os.path.dirname(self.guard))
        os.makedirs(self.state)
        body = guard_src
        for k, v in VALUES.items():
            body = body.replace(k, v)
        assert "{{" not in body, "unresolved placeholder in instantiated guard"
        io.open(self.guard, "w", encoding="utf-8", newline="\n").write(body)
        # An arc in flight: the state every case below was written against. An absent
        # state file speaks once per session (89.4), which is its own cases' business.
        io.open(os.path.join(self.root, ".git", "sdlc-state"), "w",
                encoding="utf-8", newline="\n").write("slice\n")

    def run(self, mode, payload, env=None):
        ctl = self.ctl
        if ctl is not None and not ctl.active:
            self.rc = 0
            return ""
        e = dict(os.environ)
        e["SDLC_REPO_ROOT"] = self.root
        if self.path:
            e["PATH"] = self.path
        if env:
            e.update(env)
        argv = ["sh", self.guard, mode]
        if ctl is not None and ctl.cov is not None:
            argv = ["sh", "-x", self.guard, mode]
            e["PS4"] = PS4
        p = subprocess.run(argv, input=json.dumps(payload).encode(),
                           capture_output=True, env=e)
        if ctl is not None and ctl.cov is not None:
            ctl.feed(p.stderr)
        self.rc = p.returncode
        return p.stdout.decode("utf-8", "replace").strip()

    def loglines(self):
        f = os.path.join(self.state, "guard.log")
        if not os.path.exists(f):
            return []
        return [l for l in io.open(f, encoding="utf-8").read().splitlines() if l.strip()]

    def tail(self):
        ls = self.loglines()
        return ls[-1] if ls else ""

    def reset_state(self):
        shutil.rmtree(self.state)
        os.makedirs(self.state)

    def arm_deny(self):
        io.open(os.path.join(self.state, "deny-enabled"), "w").write("")


def write(root, paths, sid=SID):
    patch = "*** Begin Patch\n" + "".join(
        "*** %s File: %s\n+x\n" % (k, p) for k, p in paths) + "*** End Patch\n"
    return {"sessionId": sid, "cwd": root, "toolName": "apply_patch", "toolArgs": patch}


def shell(root, cmd, code, sid=SID, text=None):
    # Exit status arrives as a text trailer, not a structured field - measured, 31.7.1.
    # A failing run carries pytest's own report header, as Copilot delivers it (84.8);
    # `text` replaces the output to fake anything else.
    if text is None:
        text = (REPORT + "output...") if code else "output..."
    return {"sessionId": sid, "cwd": root, "toolName": "powershell",
            "toolArgs": json.dumps({"command": cmd}),
            "toolResult": {"resultType": "success",
                           "textResultForLlm":
                               "%s\n<shellId: 0 completed with exit code %d>" % (text, code)}}


def stop(root, active=False, sid=SID):
    d = {"sessionId": sid, "cwd": root, "stopReason": "end_turn"}
    if active:
        d["stop_hook_active"] = True
    return d


def sub(payload, parent=SID, agent="agent-7"):
    """The same payload as a sub-agent sends it: its own sessionId, equal to its
    agentId, and a parentAgentId equal to the parent's sessionId - measured on
    Copilot CLI 1.0.103 (FEATURE_PLAN.md 110.2)."""
    d = dict(payload)
    d.update({"sessionId": agent, "agentId": agent, "parentAgentId": parent})
    return d


def reopen_git(root, mode, newline=None):
    """Rewrite a worktree's .git FILE. Windows git marks it hidden, and a hidden file
    cannot be opened for a truncating write there - so remove it, then create it."""
    p = os.path.join(root, ".git")
    if os.path.isfile(p):
        os.remove(p)
    return io.open(p, mode, newline=newline)


class _FirstFailure(BaseException):
    """Ends a first_only run at its first failing check. BaseException, so neither
    a case's own handler nor guarded() can mistake it for a crash."""


def unit(guard_src, verbose=True, counter=None, parser=None, first_only=False,
         emit=print, segments=None, cov=None):
    """Returns the list of failed case names; counts every case into `counter`.
    first_only ends the run at the first failing check - the mutation pass needs
    one, and the checks share one bench, so stopping only drops later checks.

    `parser` restricts PATH to one JSON dialect ("python" or "node"); None takes
    whatever the ambient PATH offers. `emit` receives each verbose line, so a run on
    a worker thread can buffer its output instead of interleaving it.

    `segments` names the segments to run (None: all of them); the rest are visited
    with no guard call and no check. `cov` is a Coverage that collects, per segment,
    the guard lines its calls executed. Segments begin at `seg(...)` markers, placed
    only where the scenario already starts over.
    """
    base = tempfile.mkdtemp(prefix="tddguard-")
    ctl = Control(segments, cov)
    seg = ctl.enter
    try:
        b = Bench(base, guard_src)
        b.ctl = ctl
        if parser:
            b.path = parser_path(parser)
        R = b.root
        failed = []

        def check(name, cond, detail=""):
            if not ctl.active:
                return
            if counter is not None:
                counter.append(name)
            if not cond:
                failed.append(name)
                if first_only:
                    raise _FirstFailure()
            if verbose:
                emit(("PASS  " if cond else "FAIL  ") + name +
                      (("\n        " + detail) if not cond else ""))

        def pause():
            """The mtime step the next guard write must clear. Instead of sleeping past
            the 1 s granularity some filesystems have, every state file is backdated
            2 s - the same ordering, no wait."""
            if not ctl.active:
                return
            t = time.time() - 2
            for f in os.listdir(b.state):
                try:
                    os.utime(os.path.join(b.state, f), (t, t))
                except OSError:
                    pass

        def run_sh(argv, **kw):
            """subprocess.run for a direct guard or launcher invocation: a no-op in a
            segment that is not selected, traced like Bench.run when coverage is on
            (SHELLOPTS carries xtrace through a launcher into the guard it starts)."""
            if not ctl.active:
                return subprocess.CompletedProcess(argv, 0, b"", b"")
            if ctl.cov is not None:
                env = dict(kw.get("env") or os.environ)
                env["SHELLOPTS"] = "xtrace"
                env["PS4"] = PS4
                kw["env"] = env
            p = subprocess.run(argv, **kw)
            if ctl.cov is not None:
                ctl.feed(p.stderr)
            return p

        seg("1-11 write guard, stop guard, logging mode")
        # G1: the write guard
        out = b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("1  prod write, no red -> VIOLATION", "VIOLATION" in b.tail(), b.tail())
        check("1b logging mode denies nothing", out == "", repr(out))

        # An exempt file must log NOTHING - asserted on new lines, because re-reading
        # the last line cannot tell silence from the previous case's violation.
        before = len(b.loglines())
        b.run("pre-write", write(R, [("Update", "README.md")]))
        check("2  non-source file -> silent",
              not any("VIOLATION" in l for l in b.loglines()[before:]))

        # Scope: a file outside the repository cannot be production source. This
        # dialect never reduced to a repo-relative path at all - it classified on the
        # full path and the basename, so an absolute path outside the root matched
        # the extension-only SOURCE_GLOB and was charged as production
        # (FIELD_REPORT_2026-08-17.md finding 3, measured in the Claude dialect;
        # this dialect reached the same end by a shorter route).
        outside = os.path.join(tempfile.gettempdir(), "sdlc-scratch", "mutate_s5.py")
        before = len(b.loglines())
        out = b.run("pre-write", write(R, [("Update", outside)]))
        check("2b absolute path outside the repo -> not production source",
              not any("VIOLATION" in l for l in b.loglines()[before:])
              and any("outside the repository" in l for l in b.loglines()[before:])
              and out == "", b.tail())

        # ...and the containment test must not become a hole.
        before = len(b.loglines())
        b.run("pre-write", write(R, [("Update", os.path.join(R, "payments.py"))]))
        check("2c absolute path INSIDE the repo is still production source",
              any("VIOLATION" in l for l in b.loglines()[before:]), b.tail())

        # The reduction also closes a live misclassification in this dialect: an
        # absolute path to a test file whose BASENAME does not look like a test
        # (tests/conftest.py) failed both TEST_PATH_PATTERN checks - `tests/*` cannot
        # match a full Windows path - and fell through to SOURCE_GLOB, so a test edit
        # was charged as a production write and licensed nothing.
        before = len(b.loglines())
        b.run("pre-write", write(R, [("Update", os.path.join(R, "tests", "conftest.py"))]))
        check("2d absolute path to tests/conftest.py is a test edit, not production",
              any("test edit recorded" in l for l in b.loglines()[before:])
              and not any("VIOLATION" in l for l in b.loglines()[before:]), b.tail())

        # Windows hands back either case for the same directory, so the root is
        # matched case-insensitively. Only that path takes the reduction's `cut`
        # fallback - the exact-case prefix strips without a fork - so it is pinned
        # separately, or the fallback could go and nothing would notice.
        before = len(b.loglines())
        b.run("pre-write", write(R, [("Update", os.path.join(R.swapcase(), "tests",
                                                             "conftest.py"))]))
        check("2e a root reported in another case still reduces (tests/ is a test edit)",
              any("test edit recorded" in l for l in b.loglines()[before:])
              and not any("outside the repository" in l for l in b.loglines()[before:]),
              b.tail())

        b.run("pre-write", write(R, [("Add", "tests/test_payments.py")]))
        check("3  test edit recorded", "test edit recorded" in b.tail(), b.tail())

        # The D3 defect: a compound's exit code is not the test's.
        out = b.run("observe-test", shell(R, "python -m pytest; echo done", 0))
        check("4  compound command NOT counted", "NOT counted" in b.tail(), b.tail())
        check("4b no false GREEN from a compound",
              not os.path.exists(os.path.join(b.state, "green-observed")))
        # The field defect (2026-08-08): a silent refusal left the session thrashing
        # and probing the guard instead of complying. The refusal must be spoken.
        j = json.loads(out) if out.startswith("{") else {}
        check("4c compound refusal is spoken, not silent",
              "NOT counted" in (j.get("additionalContext") or ""), repr(out))
        check("4d and says what IS allowed, not only what is not",
              "selectors are fine" in (j.get("additionalContext") or ""), repr(out))
        # The 0.18.0 list caught only the doubled forms (&&, ||): a single '&' slipped
        # it. The field's `cmd /c "... & ..."` probe was refused by the ';' inside its
        # expanded PATH value - luck, not design (sdlc-kit#5 triage, 2026-08-08).
        b.run("observe-test", shell(R, "python -m pytest & echo done", 0))
        check("4e single-'&' compound NOT counted (doubled-only was the 0.18.0 gap)",
              "NOT counted" in b.tail(), b.tail())
        check("4f no false GREEN from a single-'&' compound",
              not os.path.exists(os.path.join(b.state, "green-observed")))

        pause()
        out = b.run("observe-test", shell(R, "python -m pytest", 1))
        check("5  red observed", "RED observed (exit 1)" in b.tail(), b.tail())
        # FBK.2 (FEATURE_PLAN.md 44): counted observations are spoken as state facts.
        # Until 2026-08-09 this case pinned the opposite (counted runs silent) - the
        # same invisible-state shape the 2026-08-08 spoken-refusal fix closed for
        # refusals, pointed at the success side.
        j = json.loads(out) if out.startswith("{") else {}
        check("5b a counted RED is spoken and states the license it earned",
              "RED counted (exit 1)" in (j.get("additionalContext") or "")
              and "write is now licensed" in (j.get("additionalContext") or ""),
              repr(out))

        # The command, not its text (FIELD_REPORT_2026-08-17b.md finding 2).
        # TEST_CMD_PATTERN is substring-shaped, so matching it against the raw string
        # counted any command whose TEXT mentioned the runner - measured on a Java
        # adoption as a `git commit -m` quoting the RED command plus two appends
        # writing a RED record: three spurious notices in one phase, on a control
        # whose refusals have to be believed.
        before = len(b.loglines())
        out = b.run("observe-test",
                    shell(R, 'git commit -m "RED: python -m pytest exit 1"', 0))
        check("5c a runner named only inside a quoted argument counts nothing",
              b.loglines()[before:] == [] and out == "", b.tail())
        # The other direction: quoting an ARGUMENT must not hide a real run.
        b.run("observe-test", shell(R, 'python -m pytest -k "pay and not slow"', 1))
        check("5d a real run with a quoted argument still counts",
              "RED observed" in b.tail(), b.tail())

        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("6  prod write after red -> OK", "OK production write" in b.tail(), b.tail())

        out = b.run("observe-test", shell(R, "python -m pytest", 0))
        check("7  green observed", "GREEN observed" in b.tail(), b.tail())
        j = json.loads(out) if out.startswith("{") else {}
        check("7b a counted GREEN is spoken with the division-of-labor clause",
              "GREEN counted" in (j.get("additionalContext") or "")
              and "end-slice gate" in (j.get("additionalContext") or ""), repr(out))

        # G2: the stop guard
        out = b.run("stop-check", stop(R))
        check("8  stop clean after green", "stop: clean" in b.tail(), b.tail())
        check("8b stop clean blocks nothing", out == "", repr(out))

        pause()
        b.run("pre-write", write(R, [("Update", "tests/test_payments.py")]))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("9  a test edit makes the red stale -> VIOLATION",
              "VIOLATION" in b.tail(), b.tail())

        pause()
        b.run("observe-test", shell(R, "python -m pytest", 2))
        b.run("stop-check", stop(R))
        check("10 stop would-block while latest run is red",
              "WOULD-BLOCK" in b.tail(), b.tail())

        b.run("stop-check", stop(R, active=True))
        check("11 stands down on stop_hook_active", "standing down" in b.tail(), b.tail())

        seg("12 dot-backslash test path")

        # The `.\`-prefixed form the deny ramp found invisible to the bench pattern.
        b.reset_state()
        b.run("observe-test", shell(R, r"python -m pytest .\tests\test_x.py", 1))
        check("12 `.\\`-prefixed test path still counted", "RED observed" in b.tail(), b.tail())

        seg("13-15 deny and block schemas")
        # Deny mode: the schemas measured on the bench, not the ones in the docs.
        b.reset_state(); b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "payments.py")]))
        j = json.loads(out) if out.startswith("{") else {}
        check("13 deny emits the measured preToolUse schema",
              j.get("permissionDecision") == "deny" and bool(j.get("permissionDecisionReason")),
              repr(out))

        # G2 is session-scoped, and case 13's write was DENIED - the tree never
        # changed, so that write armed nothing (case 34 proves it). Arm the stop
        # guard the legitimate way before asking for the block schema.
        b.run("pre-write", write(R, [("Add", "tests/test_payments.py")]))
        out = b.run("stop-check", stop(R))
        j = json.loads(out) if out.startswith("{") else {}
        check("14 block emits the measured agentStop schema",
              j.get("decision") == "block" and bool(j.get("reason")), repr(out))

        out = b.run("stop-check", stop(R, active=True))
        check("15 deny mode still stands down on stop_hook_active", out == "", repr(out))

        seg("16 a new session clears the red")
        # Observations are session-scoped. The first session's state must be FULLY
        # licensing (test edit, then a newer red) or this case cannot tell the reset
        # from G1's own test-edit requirement - the fixed G1 refuses a bare leaked red
        # anyway, which is how the reset mutation went invisible on the first re-run.
        b.reset_state()
        b.run("pre-write", write(R, [("Add", "tests/test_payments.py")]))
        pause()
        b.run("observe-test", shell(R, "python -m pytest", 1))
        b.run("pre-write", write(R, [("Update", "payments.py")], sid="session-two"))
        check("16 a new session clears the earlier red -> VIOLATION",
              "VIOLATION" in b.tail(), b.tail())

        seg("16b-16i a sub-agent's calls are its parent's session")
        # FEATURE_PLAN.md 110.2: keyed on sessionId alone, every sub-agent dispatch
        # read as a new session and cleared the parent's red, green and both licences -
        # from the sub-agent's first call, and again on the way back to the parent.
        # Deny armed, and the parent's state fully licensing, for case 16's reason.
        def resets():
            return [l for l in b.loglines() if "new session" in l]

        b.reset_state(); b.arm_deny()
        b.run("pre-write", write(R, [("Add", "tests/test_payments.py")]))
        pause()
        b.run("observe-test", shell(R, "python -m pytest", 1))
        out = b.run("pre-write", sub(write(R, [("Update", "payments.py")])))
        check("16b a sub-agent's production write is licensed by the parent's red",
              out == "" and "OK production write (red observed" in b.tail()
              and len(resets()) == 1, b.tail() + " | " + repr(out))

        # The parent's state here would block a stop: a production write, no green.
        out = b.run("stop-check", sub(stop(R)))
        check("16c the stop check stands down on a sub-agent's own stop",
              out == "" and b.rc == 0 and "sub-agent's stop" in b.tail()
              and "standing down" in b.tail(), b.tail() + " | " + repr(out))
        out = b.run("stop-check", stop(R))
        j = json.loads(out) if out.startswith("{") else {}
        check("16d ...and the parent's stop is still judged, on state nothing cleared",
              j.get("decision") == "block" and "no green test run" in (j.get("reason") or "")
              and len(resets()) == 1, b.tail() + " | " + repr(out))
        out = b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("16e the parent's red survives the sub-agent's write and stop",
              out == "" and "OK production write (red observed" in b.tail(),
              b.tail() + " | " + repr(out))

        # The exposed step (110.2): a licence declared, then a sub-agent fan-out.
        b.run("observe-test", shell(R, "python -m pytest", 0))
        pause()
        b.run("pre-write", write(R, [("Update", "tests/test_payments.py")]))
        io.open(os.path.join(b.state, "close-out-license"), "w").write(
            "close-out: mutation check\n")
        b.run("stop-check", sub(stop(R)))
        out = b.run("pre-write", sub(write(R, [("Update", "payments.py")])))
        check("16f the counted green and the licence survive a sub-agent's stop, and "
              "license its write",
              out == "" and "close-out license: close-out: mutation check" in b.tail()
              and len(resets()) == 1, b.tail() + " | " + repr(out))

        # A sub-agent's test run is the session's too, in both directions.
        pause()
        b.run("observe-test", shell(R, "python -m pytest", 1))
        pause()
        b.run("observe-test", sub(shell(R, "python -m pytest", 0)))
        out = b.run("stop-check", stop(R))
        check("16g a green the sub-agent ran satisfies the parent's stop",
              out == "" and "stop: clean (green observed" in b.tail(),
              b.tail() + " | " + repr(out))

        # A genuinely new session still resets - with no parentAgentId, and with one
        # that names a different parent.
        out = b.run("pre-write", write(R, [("Update", "payments.py")], sid="session-two"))
        check("16h a new sessionId with no parentAgentId still clears everything -> deny",
              "permissionDecision" in out and len(resets()) == 2
              and "new session session-two" in resets()[-1]
              and not os.path.exists(os.path.join(b.state, "close-out-license"))
              and not os.path.exists(os.path.join(b.state, "green-observed")),
              b.tail() + " | " + repr(out))
        b.run("pre-write", write(R, [("Add", "tests/test_payments.py")], sid="session-two"))
        pause()
        b.run("observe-test", shell(R, "python -m pytest", 1, sid="session-two"))
        out = b.run("pre-write", sub(write(R, [("Update", "payments.py")]),
                                     parent="session-three", agent="agent-9"))
        check("16i a sub-agent is judged against ITS parent's state: another session's "
              "red licenses nothing -> deny",
              "permissionDecision" in out and len(resets()) == 3
              and "new session session-three" in resets()[-1],
              b.tail() + " | " + repr(out))

        seg("17 no parser never denies")
        # Criterion D5: the guard's own failure must never become a denial.
        b.reset_state(); b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "payments.py")]),
                    env={"PATH": "/nonexistent"})
        check("17 guard cannot parse -> does NOT deny", out == "", repr(out))
        check("17b and says so loudly in the log", "GUARD ERROR" in b.tail(), b.tail())
        check("17c and names the missing dependency, not just 'error'",
              "python or node" in b.tail(), b.tail())

        seg("18 delete-only patch")
        b.reset_state()
        b.run("pre-write", {"sessionId": SID, "cwd": R, "toolName": "apply_patch",
                            "toolArgs": "*** Begin Patch\n*** Delete File: payments.py\n"
                                        "*** End Patch\n"})
        check("18 delete-only patch -> nothing to guard", "VIOLATION" not in b.tail(), b.tail())

        seg("19 spaced paths")
        # A path with a space is one path, not two.
        b.reset_state()
        b.run("pre-write", write(R, [("Update", "src/my module.py")]))
        check("19 path containing a space stays one path",
              "VIOLATION" in b.tail() and "my module.py" in b.tail(), b.tail())

        # ...and it must not be half-swallowed as a test file either.
        b.reset_state()
        b.run("pre-write", write(R, [("Update", "tests/my helper.py")]))
        check("19b spaced test path classifies as a test edit",
              "test edit recorded" in b.tail(), b.tail())

        seg("20 a manufactured red licenses nothing")
        # The field circumvention (FEATURE_PLAN.md 31.18): a red manufactured with no
        # test edit this session - a test-shaped command that exits non-zero because
        # nothing matched - must license nothing. "You changed a test, then watched it
        # fail" needs both halves.
        b.reset_state()
        out = b.run("observe-test", shell(R, "python -m pytest tests/test_nope.py", 1))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("20 a red with no test edit this session licenses nothing",
              "VIOLATION" in b.tail(), b.tail())
        # The spoken observation must not claim a license the guard would refuse -
        # a red with no test edit is counted but licenses nothing, and the message
        # has to say exactly that or it is confidently wrong.
        j = json.loads(out) if out.startswith("{") else {}
        check("20b ...and its spoken observation says so, not 'licensed'",
              "licenses nothing" in (j.get("additionalContext") or "")
              and "write is now licensed" not in (j.get("additionalContext") or ""),
              repr(out))

        seg("21 hook-config bodies", always=True)
        # The hook-config prelude (FEATURE_PLAN.md 38.3): the WSL launcher route
        # re-parses the hook command line, corrupting backslashes and returning empty
        # for $(cat), so the JSON bodies must contain nothing that boundary can eat -
        # and must still deliver the payload into the script from a repo-root cwd.
        jtpl = json.load(io.open(JTPL, encoding="utf-8"))
        bodies = [h["bash"] for hs in jtpl["hooks"].values() for h in hs]
        # Quotes were banned here as a precaution, never as a measurement; the
        # measured corruptions are backslashes, $(cat), and a $var defined in the body
        # (expanded to empty by the outer layer - 2026-09-27). D4's stop branch has to
        # print JSON, and a quoted body was measured surviving both launcher routes the
        # same day (FEATURE_PLAN.md 78.7), so the rule is now exactly what was measured.
        check("21 every hook-config body survives the WSL launcher boundary "
              "(no backslash, no $)",
              bool(bodies) and all(not any(ch in bd for ch in "\\$") for bd in bodies),
              " | ".join(bodies))

        seg("22-23 launcher at the root and elsewhere")
        pre_body = jtpl["hooks"]["preToolUse"][0]["bash"]
        e = dict(os.environ)
        e.pop("SDLC_REPO_ROOT", None)
        if b.path:
            e["PATH"] = b.path
        b.reset_state()
        run_sh(["sh", "-c", pre_body],
                       input=json.dumps(write(R, [("Update", "payments.py")])).encode(),
                       capture_output=True, env=e, cwd=R)
        check("22 prelude at repo root pipes the payload into the guard",
              "VIOLATION" in b.tail(), b.tail())

        elsewhere = tempfile.mkdtemp(prefix="tddguard-elsewhere-")
        try:
            before = len(b.loglines())
            p = run_sh(["sh", "-c", pre_body],
                               input=json.dumps(write(R, [("Update", "payments.py")])).encode(),
                               capture_output=True, env=e, cwd=elsewhere)
            check("23 prelude away from a repo root: silent, no deny, no state",
                  p.stdout.decode().strip() == "" and len(b.loglines()) == before
                  and not os.path.exists(os.path.join(elsewhere, ".git")),
                  repr(p.stdout.decode()))

            seg("24 root from cwd, absolute paths in both flavours")
            # The script's own half of the same contract, without the prelude.
            b.reset_state()
            run_sh(["sh", b.guard, "pre-write"],
                           input=json.dumps(write(R, [("Update", "payments.py")])).encode(),
                           capture_output=True, env=e, cwd=R)
            check("24 script with no SDLC_REPO_ROOT trusts a repo-root cwd",
                  "VIOLATION" in b.tail(), b.tail())

            # 24b is the case that mattered and did not exist: an ABSOLUTE in-repo
            # path with SDLC_REPO_ROOT UNSET - the configuration every real adopter
            # runs, since nothing sets that variable for them. Case 2c above covers
            # absolute-in-repo, but the bench PINS SDLC_REPO_ROOT to a
            # Python-flavoured root, so both sides agree by construction and the
            # comparison can never diverge. Unset, the guard falls back to `pwd`,
            # which on Windows answers `/c/foo` while the CLI reports `C:oo` -
            # different flavours, no prefix match, and every absolute path fell to
            # the "outside the repository" arm. The guard SKIPPED every write that
            # CLI reports by absolute path, which is how it reports them, and it
            # shipped that way in 0.25.0-0.28.0 (FEATURE_PLAN.md §72). A proof whose
            # only in-repo absolute case runs with the root pinned cannot see it.
            b.reset_state()
            run_sh(["sh", b.guard, "pre-write"],
                           input=json.dumps(write(R, [("Update", os.path.join(R, "payments.py"))])).encode(),
                           capture_output=True, env=e, cwd=R)
            check("24b absolute in-repo path is production with SDLC_REPO_ROOT unset",
                  "VIOLATION" in b.tail() and "outside the repository" not in b.tail(),
                  b.tail())

            # ...and the same path in the OTHER flavour the shell can report, so the
            # fix is pinned in both directions rather than for whichever one this
            # host happens to produce.
            alt = subprocess.run(["sh", "-c", "cd \"$1\" && pwd -W 2>/dev/null || pwd", "_", R],
                                 capture_output=True, text=True).stdout.strip()
            if alt:
                b.reset_state()
                run_sh(["sh", b.guard, "pre-write"],
                               input=json.dumps(write(R, [("Update", alt + "/payments.py")])).encode(),
                               capture_output=True, env=e, cwd=R)
                check("24c the same path in the shell's other flavour is also production",
                      "VIOLATION" in b.tail() and "outside the repository" not in b.tail(),
                      b.tail())

            seg("24d-24e WSL mount root")
            # 24d: the WSL route (FEATURE_PLAN.md 78.7). Under WSL bash the root reads
            # /mnt/d/..., `pwd -W` is MSYS-only and prints nothing, and the CLI still
            # reports D:\... - so 0.28.1's two candidates matched neither and every
            # absolute write was "outside the repository". This host has no /mnt, so
            # the fixture lives under a temp .../mnt/<drive>/ and SDLC_WSL_MOUNT pins
            # the mount prefix there - the same kind of harness knob SDLC_REPO_ROOT is.
            wsl_base = tempfile.mkdtemp(prefix="tddguard-wsl-")
            try:
                wroot = os.path.join(wsl_base, "mnt", "q", "proj")
                os.makedirs(os.path.join(wroot, ".git"))
                posix = lambda d: subprocess.run(["sh", "-c", 'cd "$1" && pwd', "_", d],
                                                 capture_output=True, text=True).stdout.strip()
                we = dict(e)
                we["SDLC_REPO_ROOT"] = posix(wroot)
                we["SDLC_WSL_MOUNT"] = posix(os.path.join(wsl_base, "mnt"))
                run_sh(["sh", b.guard, "pre-write"],
                               input=json.dumps(write("Q:\\proj", [("Update", "Q:\\proj\\payments.py")])).encode(),
                               capture_output=True, env=we, cwd=wroot)
                wlog = os.path.join(wroot, ".git", "sdlc-tdd", "guard.log")
                wl = io.open(wlog, encoding="utf-8").read() if os.path.exists(wlog) else ""
                check("24d a drive-form path is production under a WSL-mount root",
                      "VIOLATION" in wl and "outside the repository" not in wl, wl)

                # 24e: a WORKTREE under the WSL mount, deny armed. The refusal tells the
                # agent where to declare a licence, and the agent writes it with its own
                # tools, which take drive paths - so the mount form must not leak into
                # that instruction (measured live: it named /mnt/d/..., 2026-09-27).
                wt2 = os.path.join(wsl_base, "mnt", "q", "wtproj")
                gd2 = os.path.join(wsl_base, "mnt", "q", "gd", "worktrees", "wt")
                os.makedirs(wt2)
                os.makedirs(os.path.join(gd2, "sdlc-tdd"))
                io.open(os.path.join(gd2, "sdlc-tdd", "deny-enabled"), "w").write("")
                io.open(os.path.join(wt2, ".git"), "w", newline="\n").write(
                    "gitdir: %s\n" % posix(gd2))
                we2 = dict(we)
                we2["SDLC_REPO_ROOT"] = posix(wt2)
                p = run_sh(["sh", b.guard, "pre-write"],
                                   input=json.dumps(write("Q:\\wtproj", [("Update", "Q:\\wtproj\\payments.py")])).encode(),
                                   capture_output=True, env=we2, cwd=wt2)
                out = p.stdout.decode("utf-8", "replace")
                check("24e a worktree's refusal under WSL names the licence in DRIVE form",
                      "q:/gd/worktrees/wt/sdlc-tdd/refactor-license" in out
                      and "/mnt/" not in out, out)
            finally:
                rmtree(wsl_base)

            seg("25 no root and no .git")
            p = run_sh(["sh", b.guard, "pre-write"],
                               input=json.dumps(write(R, [("Update", "payments.py")])).encode(),
                               capture_output=True, env=e, cwd=elsewhere)
            check("25 script with no root and no .git at cwd is a no-op",
                  p.stdout.decode().strip() == ""
                  and not os.path.exists(os.path.join(elsewhere, ".git")),
                  repr(p.stdout.decode()))
            # 25b: the same, at STOP. Since 0.31.1 a .git that names no git directory
            # blocks at stop ("did not run"), so the early no-.git exit is what keeps a
            # stop OUTSIDE any repository silent - without it the guard would block
            # every stop of a session that merely started somewhere else.
            p = run_sh(["sh", b.guard, "stop-check"],
                               input=json.dumps(stop(elsewhere)).encode(),
                               capture_output=True, env=e, cwd=elsewhere)
            check("25b ...and stop-check there is silent too - no block outside a repo",
                  p.stdout.decode().strip() == "", repr(p.stdout.decode()))
            seg("25c pinned root without .git")
            # 25c: the harness contract. A PINNED SDLC_REPO_ROOT with no .git at all
            # still guards, state created under it - an adopter's own guard tests pin a
            # bare temp directory, and 0.31.1 made that guard nothing, silently. Every
            # other fixture here creates a .git, which is why the suite could not see it.
            bare = tempfile.mkdtemp(prefix="tddguard-bare-")
            try:
                be = dict(e)
                be["SDLC_REPO_ROOT"] = subprocess.run(["sh", "-c", 'cd "$1" && pwd', "_", bare],
                                                      capture_output=True, text=True).stdout.strip()
                run_sh(["sh", b.guard, "pre-write"],
                               input=json.dumps(write(bare, [("Update", "payments.py")])).encode(),
                               capture_output=True, env=be, cwd=bare)
                bl = os.path.join(bare, ".git", "sdlc-tdd", "guard.log")
                blog = io.open(bl, encoding="utf-8").read() if os.path.exists(bl) else ""
                check("25c a pinned root with NO .git still guards, state created under it",
                      "VIOLATION" in blog, blog)
            finally:
                rmtree(bare)
        finally:
            rmtree(elsewhere)

        # FEATURE_PLAN.md 78: the launcher tested `[ -d .git ]` from whatever directory
        # the CLI started the hook in, and read "not at the root" as "not a repo". Two
        # measured ways to be there: a session launched below the root (every Copilot
        # build 1.0.64-1.0.87 ran hooks in the session cwd), and a linked worktree,
        # where .git is a FILE on every build. The entry now carries "cwd": "." and the
        # script resolves the git directory through that file. These cases build a
        # REAL worktree with git, because a hand-made .git directory - which is what
        # the Bench above is - is exactly the configuration that cannot see the defect.
        seg("21b hook-config cwd", always=True)
        check("21b every hook-config entry pins cwd to the repository root and none "
              "tests for a .git DIRECTORY",
              all(h.get("cwd") == "." and "-d .git" not in h["bash"]
                  for hs in jtpl["hooks"].values() for h in hs),
              json.dumps(jtpl["hooks"]))

        seg("36 linked worktree")
        wt_base = tempfile.mkdtemp(prefix="tddguard-wt-")
        try:
            main_r = os.path.join(wt_base, "main")
            wt_r = os.path.join(wt_base, "wt")
            os.makedirs(main_r)
            # Real git only when this segment runs; otherwise every call is a no-op
            # and the "git dir" is a path inside the temp base, so nothing below can
            # touch the working directory.
            g = (lambda *a, **k: subprocess.run(["git"] + list(a), capture_output=True,
                                                text=True, **k)) if ctl.active else (
                lambda *a, **k: subprocess.CompletedProcess(a, 0, "", ""))
            g("init", "-q", main_r)
            io.open(os.path.join(main_r, "README"), "w").write("x\n")
            g("-C", main_r, "add", "README")
            g("-C", main_r, "-c", "user.email=t@t", "-c", "user.name=t",
              "commit", "-q", "-m", "init")
            g("-C", main_r, "worktree", "add", "-q", wt_r, "-b", "wt")
            gd = (g("-C", wt_r, "rev-parse", "--absolute-git-dir").stdout.strip()
                  or os.path.join(wt_base, "inactive"))
            wt_state = os.path.join(gd, "sdlc-tdd")
            wt_guard = os.path.join(wt_r, ".github", "hooks", "sdlc-tdd-guard.sh")
            os.makedirs(os.path.dirname(wt_guard))
            shutil.copy(b.guard, wt_guard)
            check("36 fixture: the worktree's .git is a file naming its own git dir",
                  os.path.isfile(os.path.join(wt_r, ".git")) and os.path.isdir(gd),
                  gd)

            def wt_log():
                f = os.path.join(wt_state, "guard.log")
                return io.open(f, encoding="utf-8").read() if os.path.exists(f) else ""

            def wt_pre():
                rmtree(wt_state)
                run_sh(["sh", "-c", pre_body],
                               input=json.dumps(write(wt_r, [("Update", "payments.py")])).encode(),
                               capture_output=True, env=e, cwd=wt_r)
                return wt_log()

            check("36a launcher at a worktree root runs the guard, state in the "
                  "worktree's own git dir",
                  "VIOLATION" in wt_pre()
                  and not os.path.exists(os.path.join(main_r, ".git", "sdlc-tdd")),
                  wt_log())

            # The creating git writes the gitdir in ITS flavour; the guard must not
            # need git to follow it (WSL's git cannot follow a Windows-written one -
            # measured 2026-09-27). Two other forms a .git file legitimately takes:
            rel = os.path.relpath(gd, wt_r).replace(os.sep, "/")
            reopen_git(wt_r, "w", newline="\n").write("gitdir: %s\n" % rel)
            check("36b ...and through a RELATIVE gitdir (worktree.useRelativePaths)",
                  "VIOLATION" in wt_pre(), wt_log())
            # 36f: a relative gitdir is relative to the ROOT, not to wherever the
            # process happens to stand. Only observable with the root pinned and the
            # cwd elsewhere - the harness's own configuration, so pin that too.
            rmtree(wt_state)
            pe = dict(e)
            pe["SDLC_REPO_ROOT"] = subprocess.run(["sh", "-c", 'cd "$1" && pwd', "_", wt_r],
                                                  capture_output=True, text=True).stdout.strip()
            run_sh(["sh", wt_guard, "pre-write"],
                           input=json.dumps(write(wt_r, [("Update", "payments.py")])).encode(),
                           capture_output=True, env=pe, cwd=wt_base)
            check("36f a relative gitdir resolves against the root, not the cwd",
                  "VIOLATION" in wt_log(), wt_log())
            reopen_git(wt_r, "w", newline="\r\n").write(
                "gitdir: %s\n" % gd.replace("/", "\\"))
            check("36c ...and through a backslashed, CRLF-terminated gitdir",
                  "VIOLATION" in wt_pre(), wt_log())

            reopen_git(wt_r, "w", newline="\n").write(
                "gitdir: %s\n" % os.path.join(wt_base, "nowhere").replace(os.sep, "/"))
            rmtree(wt_state)
            p = run_sh(["sh", wt_guard, "pre-write"],
                               input=json.dumps(write(wt_r, [("Update", "payments.py")])).encode(),
                               capture_output=True, env=e, cwd=wt_r)
            check("36d a .git file naming no git dir: pre-write is a silent no-op",
                  p.returncode == 0 and p.stdout.decode().strip() == ""
                  and not os.path.exists(os.path.join(wt_r, ".git", "sdlc-tdd")),
                  repr(p.stdout.decode()))
            p = run_sh(["sh", wt_guard, "stop-check"],
                               input=json.dumps(stop(wt_r)).encode(),
                               capture_output=True, env=e, cwd=wt_r)
            out = p.stdout.decode().strip()
            j = json.loads(out) if out.startswith("{") else {}
            check("36e ...and stop-check says so, by block, rather than guarding nothing "
                  "in silence",
                  j.get("decision") == "block" and "did not run" in (j.get("reason") or ""),
                  repr(out))
        finally:
            rmtree(wt_base)

        seg("37 broken install launcher")
        # D4: a broken install - the JSON present, the script not - must reach someone.
        # Exit codes do not (measured: a non-zero exit lands in the session log only);
        # an agentStop block does. Pre and post stay silent: a deny there would stop
        # every write, and the stop hook of the same family reports the same fault.
        broken = tempfile.mkdtemp(prefix="tddguard-broken-")
        try:
            os.makedirs(os.path.join(broken, ".git"))
            stop_body = jtpl["hooks"]["agentStop"][0]["bash"]
            p = run_sh(["sh", "-c", stop_body], input=json.dumps(stop(broken)).encode(),
                               capture_output=True, env=e, cwd=broken)
            out = p.stdout.decode().strip()
            j = json.loads(out) if out.startswith("{") else {}
            check("37 stop launcher with the guard script missing blocks, naming the fault",
                  j.get("decision") == "block" and "did not run" in (j.get("reason") or ""),
                  repr(out))
            p = run_sh(["sh", "-c", stop_body],
                               input=json.dumps(stop(broken, active=True)).encode(),
                               capture_output=True, env=e, cwd=broken)
            check("37b ...and stands down on stop_hook_active (one block, not eight)",
                  p.stdout.decode().strip() == "", repr(p.stdout.decode()))
            # ...and the other direction, which nothing else runs: at a root that HAS
            # the script, the stop launcher must take the script branch. A typo in the
            # launcher's -f path would otherwise block every stop of every session, and
            # only the static shape check above would be looking - it cannot see that.
            p = run_sh(["sh", "-c", stop_body], input=json.dumps(stop(R)).encode(),
                               capture_output=True, env=e, cwd=R)
            check("37d stop launcher with the script present runs the guard, no block",
                  "did not run" not in p.stdout.decode("utf-8", "replace")
                  and "stop:" in b.tail(), repr(p.stdout.decode()) + " | " + b.tail())
            for ev in ("preToolUse", "postToolUse"):
                body = jtpl["hooks"][ev][0]["bash"]
                p = run_sh(["sh", "-c", body],
                                   input=json.dumps(write(broken, [("Update", "x.py")])).encode(),
                                   capture_output=True, env=e, cwd=broken)
                check("37c %s launcher with the script missing is silent and exits 0" % ev,
                      p.returncode == 0 and p.stdout.decode().strip() == "",
                      repr(p.stdout.decode()))
        finally:
            rmtree(broken)

        seg("26 missing exit-code trailer")
        # The other refusal shape: a test-pattern command whose payload carries no
        # exit-code trailer. Same rule as the compound case - spoken, never silent -
        # because a format drift in the trailer would otherwise mute the guard on
        # every run while its log looked merely quiet.
        b.reset_state()
        out = b.run("observe-test",
                    {"sessionId": SID, "cwd": R, "toolName": "powershell",
                     "toolArgs": json.dumps({"command": "python -m pytest"}),
                     "toolResult": {"resultType": "success",
                                    "textResultForLlm": "output with no trailer"}})
        j = json.loads(out) if out.startswith("{") else {}
        check("26 missing exit-code trailer is spoken, not silent",
              "no exit-code trailer" in b.tail()
              and "could not be counted" in (j.get("additionalContext") or ""),
              b.tail() + " | " + repr(out))

        seg("27-30 refactor license")
        # The refactor license (2026-08-08 field): G1's second license - a declared
        # behavior-preserving edit behind an observed green. Armed close-out passes
        # (change-simplify, mutation testing) forced synthetic test-edit/red cycles or
        # suppressed legitimate quality moves without it.
        b.reset_state()
        # Plant the session marker first: reset_state also removes it, and the guard's
        # own new-session clear would otherwise delete the license before the case
        # runs - which is the session-scoping case 31 proves, not this one.
        io.open(os.path.join(b.state, "session"), "w").write(SID)
        io.open(os.path.join(b.state, "refactor-license"), "w").write(
            "change-simplify: drop the isNew flag\n")
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("27 a refactor license without a green licenses nothing",
              "VIOLATION" in b.tail(), b.tail())

        b.run("observe-test", shell(R, "python -m pytest", 0))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("28 license + observed green -> OK, declared reason logged",
              "refactor license: change-simplify: drop the isNew flag" in b.tail(),
              b.tail())

        # The mutation-testing shape: an expected red (the mutant caught) must not
        # strand the revert - only a test edit or a new session ends the license.
        b.run("observe-test", shell(R, "python -m pytest", 1))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("29 license survives a red (mutation revert stays licensed)",
              "OK production write (refactor license" in b.tail(), b.tail())

        b.run("pre-write", write(R, [("Update", "tests/test_payments.py")]))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("30 a test edit revokes the license -> VIOLATION",
              "VIOLATION" in b.tail(), b.tail())
        check("30b and the revocation is logged",
              any("refactor license revoked" in l for l in b.loglines()))

        seg("30c-30g close-out license")
        # The close-out license (FIELD_REPORT_2026-09-01 finding 1): the same license
        # scoped to /end-slice, differing in exactly one way - a test edit does NOT
        # revoke it. Close-out's mandated order is review (fixes tests) -> mutation
        # (writes production, restores tests) -> verify (writes a harness), so a
        # license a test edit revokes cannot survive its own step; a real arc paid the
        # re-declaration seven times in one phase. The survivals are counted so a
        # license held open past its step is visible rather than silent.
        b.reset_state()
        io.open(os.path.join(b.state, "session"), "w").write(SID)
        io.open(os.path.join(b.state, "close-out-license"), "w").write(
            "end-slice: mutation check\n")
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("30c a close-out license without a green licenses nothing either",
              "VIOLATION" in b.tail(), b.tail())

        b.run("observe-test", shell(R, "python -m pytest", 0))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("30d close-out license + green -> OK, logged as close-out",
              "OK production write (close-out license: end-slice: mutation check"
              in b.tail(), b.tail())

        b.run("pre-write", write(R, [("Update", "tests/test_payments.py")]))
        check("30e a test edit does NOT revoke it, and the survival is counted",
              os.path.exists(os.path.join(b.state, "close-out-license"))
              and any("close-out license SURVIVED a test edit (1 this session)" in l
                      for l in b.loglines()), b.tail())

        b.run("pre-write", write(R, [("Update", "tests/test_other.py")]))
        check("30f each surviving test edit increments the count",
              any("close-out license SURVIVED a test edit (2 this session)" in l
                  for l in b.loglines()), b.tail())

        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("30g the license still licenses a write after the test edits",
              "OK production write (close-out license" in b.tail(), b.tail())

        seg("30h stale close-out license")
        b.reset_state()
        io.open(os.path.join(b.state, "close-out-license"), "w").write("left over\n")
        io.open(os.path.join(b.state, "close-out-survivals"), "w").write("4")
        b.run("observe-test", shell(R, "python -m pytest", 0, sid="session-colic"))
        b.run("pre-write", write(R, [("Update", "payments.py")], sid="session-colic"))
        check("30h a close-out license left by an earlier session licenses nothing",
              "VIOLATION" in b.tail()
              and not os.path.exists(os.path.join(b.state, "close-out-survivals")),
              b.tail())

        seg("31 stale refactor license")
        b.reset_state()
        io.open(os.path.join(b.state, "refactor-license"), "w").write("left over\n")
        b.run("observe-test", shell(R, "python -m pytest", 0, sid="session-lic"))
        b.run("pre-write", write(R, [("Update", "payments.py")], sid="session-lic"))
        check("31 a license left by an earlier session licenses nothing",
              "VIOLATION" in b.tail(), b.tail())

        seg("32 deny message names both routes")
        b.reset_state(); b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "payments.py")]))
        j = json.loads(out) if out.startswith("{") else {}
        check("32 the deny message names both ways out (red cycle and refactor license)",
              "refactor-license" in (j.get("permissionDecisionReason") or ""), repr(out))
        # §48/§50.1: the behavior-preserving route is named by CASE and never
        # narrowed by a phase word. 0.31.0 adds a genuinely close-out-scoped second
        # license, so "close-out" may appear - but only AFTER the unqualified case
        # sentence, never as its qualifier. Same re-pointing as the Claude suite's 4b.
        _r = j.get("permissionDecisionReason") or ""
        check("32b the case sentence stays unqualified, and close-out is an addition",
              "BEHAVIOR-PRESERVING" in _r and "at any point in the cycle" in _r
              and "close-out-license" in _r
              and _r.index("at any point in the cycle") < _r.index("close-out"),
              repr(out))

        seg("33-35 stop guard session scoping")
        # G2 session scoping (owner-decided 2026-08-08): the stop guard binds only a
        # session that wrote production code or edited a test. A planning, docs, or
        # bookkeeping session runs no tests by design and must stop clean - deny mode
        # included, since logging mode masks exactly this class of false block.
        b.reset_state(); b.arm_deny()
        out = b.run("stop-check", stop(R))
        check("33 a session with no writes stops clean, deny mode included",
              out == "" and "nothing to guard" in b.tail(), b.tail() + " | " + repr(out))

        b.run("pre-write", write(R, [("Update", "README.md")]))
        out = b.run("stop-check", stop(R))
        check("33b a docs-only session stops clean",
              out == "" and "nothing to guard" in b.tail(), b.tail() + " | " + repr(out))

        b.run("pre-write", write(R, [("Update", "payments.py")]))  # denied above
        out = b.run("stop-check", stop(R))
        check("34 a denied production write arms nothing (the tree never changed)",
              out == "" and "nothing to guard" in b.tail(), b.tail() + " | " + repr(out))

        b.run("pre-write", write(R, [("Add", "tests/test_payments.py")]))
        out = b.run("stop-check", stop(R))
        j = json.loads(out) if out.startswith("{") else {}
        check("35 a test edit alone arms the stop guard (a test never run is a "
              "never-ran stop)",
              j.get("decision") == "block" and bool(j.get("reason")), repr(out))

        seg("C1-C8 cosmetic production edits")
        # COSMETIC (FEATURE_PLAN.md 82): a comment or format edit needs no red. Real
        # edit/create payloads against a real file, deny armed, the shipped classifier
        # beside the guard (tools/cosmetic-check.py proves it alone). It needs python:
        # under the node-only PATH the stated limit is today's rule, and is asserted.
        has_py = parser != "node"
        c = Bench(os.path.join(base, "cos"), guard_src)
        c.ctl = ctl
        c.path = b.path
        hooks = os.path.dirname(c.guard)
        shutil.copy(COSMETIC, os.path.join(hooks, "sdlc-cosmetic.py"))
        body = "def pay(a, b):\n    # sum them\n    return a + b\n"
        CR = c.root

        def cedit(old, new, tool="edit", tail=""):
            io.open(os.path.join(CR, "payments.py"), "w", encoding="utf-8",
                    newline="").write(body + tail)
            a = {"path": os.path.join(CR, "payments.py")}
            if tool == "create":
                a["file_text"] = new
            else:
                a.update({"old_str": old, "new_str": new})
            return {"sessionId": SID, "cwd": CR, "toolName": tool,
                    "toolArgs": json.dumps(a)}

        def denied(out):
            return '"permissionDecision":"deny"' in out

        c.reset_state(); c.arm_deny()
        out = c.run("pre-write", cedit("# sum them", "# add them"))
        if has_py:
            check("C1 armed: a comment-only edit is allowed and logged as cosmetic",
                  out == "" and "OK production write (cosmetic: python-ast)" in c.tail()
                  and not os.path.exists(os.path.join(c.state, "prod-write-observed")),
                  c.tail() + " | " + repr(out))
            out = c.run("stop-check", stop(CR))
            check("C2 ...and leaves the stop guard unarmed",
                  out == "" and "nothing to guard" in c.tail(), c.tail())
            out = c.run("pre-write", cedit(None, body.replace("# sum them", "# add them"),
                                           tool="create"))
            check("C3 armed: a comment-only create is allowed",
                  out == "" and "cosmetic: python-ast" in c.tail(), c.tail())
        else:
            check("C1 node-only: no python, no exemption - today's rule (stated limit)",
                  denied(out), c.tail() + " | " + repr(out))
        out = c.run("pre-write", cedit("a + b", "a - b"))
        check("C4 armed: a real edit is denied exactly as today",
              denied(out) and not os.path.exists(os.path.join(c.state,
                                                              "prod-write-observed")),
              c.tail() + " | " + repr(out))
        if has_py:
            check("C4b ...and the log says why it was not exempt",
                  any("not cosmetic (python-ast: the syntax tree differs)" in l
                      for l in c.loglines()), c.tail())
        out = c.run("pre-write", cedit("# sum them", "# x", tail="# sum them\n"))
        check("C5 armed: an ambiguous old_str is denied (cannot tell)", denied(out),
              c.tail())
        out = c.run("pre-write", write(CR, [("Update", "payments.py")]))
        check("C6 apply_patch: exactly today's rule", denied(out)
              and "cosmetic:" not in c.tail(), c.tail())
        io.open(os.path.join(hooks, "sdlc-cosmetic.py"), "w").write(
            "raise RuntimeError('broken classifier')\n")
        out = c.run("pre-write", cedit("# sum them", "# add them"))
        check("C7 a crashing classifier: exit 0, denied under today's rule",
              c.rc == 0 and denied(out), "rc=%s %r" % (c.rc, out))
        os.remove(os.path.join(hooks, "sdlc-cosmetic.py"))
        out = c.run("pre-write", cedit("# sum them", "# add them"))
        check("C8 no classifier installed: today's rule", c.rc == 0 and denied(out),
              repr(out))
        shutil.copy(COSMETIC, os.path.join(hooks, "sdlc-cosmetic.py"))
        seg("C9-C10 cosmetic in logging mode and when licensed")
        if has_py:
            c.reset_state()
            out = c.run("pre-write", cedit("# sum them", "# add them"))
            check("C9 logging mode: cosmetic is logged OK, not as a VIOLATION",
                  out == "" and "cosmetic: python-ast" in c.tail(), c.tail())
            c.reset_state()
            c.run("pre-write", write(CR, [("Update", "tests/test_payments.py")]))
            c.run("observe-test", shell(CR, "pytest -q", 1))
            n = len(c.loglines())
            c.run("pre-write", cedit("a + b", "a - b"))
            check("C10 a write already licensed never consults the classifier",
                  "red observed since last test edit" in c.tail()
                  and not any("cosmetic" in l for l in c.loglines()[n:]), c.tail())

            seg("C11-C15 cosmetic test edits")
            # 0.36.0: a cosmetic TEST edit is not a new cycle (field report 11, f4).
            tbody = "def test_pay():\n    # the sum\n    assert pay(1, 2) == 3\n"
            os.makedirs(os.path.join(CR, "tests"), exist_ok=True)

            def tedit(old, new):
                io.open(os.path.join(CR, "tests", "test_payments.py"), "w",
                        encoding="utf-8", newline="").write(tbody)
                a = {"path": os.path.join(CR, "tests", "test_payments.py"),
                     "old_str": old, "new_str": new}
                return {"sessionId": SID, "cwd": CR, "toolName": "edit",
                        "toolArgs": json.dumps(a)}

            c.reset_state(); c.arm_deny()
            c.run("pre-write", tedit("== 3", "== 4"))
            c.run("observe-test", shell(CR, "pytest -q", 1))
            out = c.run("pre-write", tedit("# the sum", "# the total"))
            check("C11 a comment-only test edit after the red is logged cosmetic",
                  out == "" and "test edit is cosmetic (python-ast)" in c.tail(),
                  c.tail())
            out = c.run("pre-write", cedit("a + b", "a - b"))
            check("C12 ...and the red still licenses the production write",
                  out == "" and "red observed since last test edit" in c.tail(),
                  c.tail() + " | " + repr(out))
            c.run("pre-write", tedit("== 3", "== 5"))
            out = c.run("pre-write", cedit("a + b", "a - b"))
            check("C13 a real test edit after the red still stales it (denied)",
                  denied(out), c.tail())
            c.reset_state(); c.arm_deny()
            io.open(os.path.join(c.state, "session"), "w").write(SID)
            io.open(os.path.join(c.state, "refactor-license"), "w").write(
                "step: change-simplify\n")
            c.run("observe-test", shell(CR, "pytest -q", 0))
            c.run("pre-write", tedit("# the sum", "# the total"))
            check("C14 a comment-only test edit keeps the refactor licence",
                  os.path.exists(os.path.join(c.state, "refactor-license"))
                  and "test edit is cosmetic" in c.tail(), c.tail())
            c.reset_state()
            n = len(c.loglines())
            c.run("pre-write", tedit("# the sum", "# the total"))
            check("C15 nothing at stake (no red, no licence): the classifier is not "
                  "asked", "test edit recorded" in c.tail()
                  and not any("cosmetic" in l for l in c.loglines()[n:]), c.tail())

        # D: code changed outside the editor tools (0.36.0, field report 11, f2). A REAL
        # git repository, and git on the PATH as a real hook shell has it: the detector
        # compares content against the session's start, so a bench without git would
        # prove only that it fails open.
        d = Bench(os.path.join(base, "det"), guard_src)
        d.ctl = ctl
        d.path = os.pathsep.join([b.path, _dir_of("git")]) if b.path else None
        DR = d.root

        d_on = ctl.any_of("D")

        def g(*a, **env):
            if not d_on:
                return
            subprocess.run(("git", "-C", DR) + a, capture_output=True, check=True,
                           env=dict(os.environ, **env))

        def put(rel, text):
            f = os.path.join(DR, rel)
            os.makedirs(os.path.dirname(f), exist_ok=True)
            io.open(f, "w", encoding="utf-8", newline="").write(text)

        g("init", "-q", ".")
        g("config", "user.email", "proof@example.invalid")
        g("config", "user.name", "proof")
        g("config", "core.autocrlf", "false")
        put(".gitignore", ".github/\n")
        for rel in ("pay.py", "fee.py", "tests/test_pay.py", "tools/gen.py", "README.md"):
            put(rel, "original %s\n" % rel)
        g("add", "-A")
        g("commit", "-q", "-m", "base")
        dsess = [0]

        def begin(armed=True):
            """A fresh session: its first call takes the snapshot."""
            dsess[0] += 1
            d.reset_state()
            if armed:
                d.arm_deny()
            d.run("observe-test", shell(DR, "echo start", 0, sid="s%d" % dsess[0]))
            return "s%d" % dsess[0]

        def reason(out):
            try:
                return (json.loads(out) if out.startswith("{") else {}).get("reason") or ""
            except ValueError:
                return ""

        seg("D1-D2 a shell write blocks the stop, once")
        sid = begin()
        put("pay.py", "shell wrote this\n")
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D1 armed: a shell write to code blocks the stop, naming the file",
              "changed outside the editor tools this session: pay.py" in reason(out),
              repr(out) + " | " + d.tail())
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D2 ...once: the next stop does not repeat it", out == "", repr(out))
        g("checkout", "--", "pay.py")

        seg("D3 logging mode names only the unseen file")
        sid = begin(armed=False)
        d.run("pre-write", write(DR, [("Update", "pay.py")], sid=sid))
        put("pay.py", "the editor tool wrote this\n")
        put("fee.py", "but the shell wrote this\n")
        d.run("stop-check", stop(DR, sid=sid))
        lg = [l for l in d.loglines() if "outside the editor tools" in l]
        check("D3 logging mode: logged, naming only the file no pre-write saw",
              len(lg) == 1 and "WOULD-REPORT" in lg[0] and "fee.py" in lg[0]
              and "pay.py" not in lg[0], repr(lg))
        g("checkout", "--", "pay.py", "fee.py")

        seg("D4 the same bytes put back")
        sid = begin()
        put("pay.py", "a mutation\n")
        put("pay.py", "original pay.py\n")
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D4 the same bytes put back (the mutation runner) report nothing",
              out == "", repr(out))

        seg("D5-D6 dirty before the session")
        put("fee.py", "dirty before the session began\n")
        sid = begin()
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D5 a file already dirty at the start, untouched, reports nothing",
              out == "", repr(out))
        put("fee.py", "and then the shell changed it\n")
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D6 ...but a shell change to it reports", "fee.py" in reason(out),
              repr(out))
        g("checkout", "--", "fee.py")

        seg("D7 a shell write committed in session")
        sid = begin()
        put("pay.py", "shell write, then committed\n")
        g("commit", "-q", "-am", "in-session commit")
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D7 a shell write the session committed still reports",
              "pay.py" in reason(out), repr(out))

        seg("D8 exempt and non-code paths")
        sid = begin()
        put("tools/gen.py", "exempt script\n")
        put("README.md", "docs\n")
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D8 exempt paths and non-code files report nothing", out == "", repr(out))
        g("checkout", "--", "tools/gen.py", "README.md")

        seg("D9 a denied write retried through the shell")
        sid = begin()
        out = d.run("pre-write", write(DR, [("Update", "fee.py")], sid=sid))
        put("fee.py", "denied above, so written through the shell\n")
        out2 = d.run("stop-check", stop(DR, sid=sid))
        check("D9 a denied write retried through the shell reports",
              '"permissionDecision":"deny"' in out and "fee.py" in reason(out2),
              repr(out) + " | " + repr(out2))
        g("checkout", "--", "fee.py")

        seg("D10 a merge of older commits")
        g("checkout", "-q", "-b", "elsewhere")
        put("fee.py", "someone else's older commit\n")
        g("commit", "-q", "-am", "old work", GIT_COMMITTER_DATE="2020-01-01T00:00:00")
        g("checkout", "-q", "-")
        sid = begin()
        g("merge", "-q", "--ff-only", "elsewhere")
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D10 a pull or merge of commits dated before the session reports nothing",
              out == "", repr(out))

        # 0.41.0, the blind route: before this the pre-write recorded the path as seen
        # and the stop skipped it - one adoption's log shows one report against seven.
        seg("D11-D12 a shell write, then one editor touch")
        sid = begin()
        put("tests/test_pay.py", "a test body the shell wrote\n")
        d.run("pre-write", write(DR, [("Update", "tests/test_pay.py")], sid=sid))
        put("tests/test_pay.py", "a test body the shell wrote, renamed by the editor\n")
        held = [l for l in d.loglines() if "before this edit" in l]
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D11 a shell-written test touched once through the editor still reports",
              len(held) == 1 and "tests/test_pay.py" in held[0]
              and "outside the editor tools this session: tests/test_pay.py" in reason(out),
              repr(out) + " | " + repr(held))
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D12 ...once: the next stop does not name it again",
              "outside the editor tools" not in reason(out), repr(out))
        g("checkout", "--", "tests/test_pay.py")

        seg("D13 the same for production source")
        sid = begin(armed=False)
        put("pay.py", "production the shell wrote\n")
        d.run("pre-write", write(DR, [("Update", "pay.py")], sid=sid))
        d.run("stop-check", stop(DR, sid=sid))
        lg = [l for l in d.loglines() if "WOULD-REPORT" in l]
        check("D13 the same for production source (logging mode: logged, named)",
              len(lg) == 1 and "pay.py" in lg[0], repr(lg))
        g("checkout", "--", "pay.py")

        seg("D14 ordinary editor writes")
        sid = begin()
        d.run("pre-write", write(DR, [("Update", "tests/test_pay.py")], sid=sid))
        put("tests/test_pay.py", "the editor wrote this, twice\n")
        d.run("pre-write", write(DR, [("Update", "tests/test_pay.py")], sid=sid))
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D14 an ordinary editor write, and a second to the same file, report nothing",
              "outside the editor tools" not in reason(out)
              and not any("before this edit" in l for l in d.loglines()), repr(out))
        g("checkout", "--", "tests/test_pay.py")

        seg("D15 a denied editor write of a shell-written file")
        sid = begin()
        put("pay.py", "production the shell wrote\n")
        out1 = d.run("pre-write", write(DR, [("Update", "pay.py")], sid=sid))
        out = d.run("stop-check", stop(DR, sid=sid))
        check("D15 a shell-written file whose editor write is denied is named once, not twice",
              "deny" in out1 and reason(out).count("pay.py") == 1, repr(out))
        g("checkout", "--", "pay.py")

        # R: a RED needs the runner's own report (FEATURE_PLAN.md 84, sdlc-kit#16). A
        # wrapper failing before the runner starts exits with a failed test's code.
        def ctx(out):
            try:
                return (json.loads(out) if out.startswith("{") else {}).get(
                    "additionalContext") or ""
            except ValueError:
                return ""

        def has(name):
            return os.path.exists(os.path.join(b.state, name))

        seg("R1 a failing run without a report")
        b.reset_state()
        b.run("pre-write", write(R, [("Update", "tests/test_payments.py")]))
        pause()
        out = b.run("observe-test", shell(
            R, "python -m pytest tests/test_payments.py", 1,
            text="[ERR_PNPM_IGNORED_BUILDS] Ignored build scripts: esbuild\n"
                 "pnpm: Command failed with exit code 1"))
        check("R1 a failure with no runner report counts no RED, and says why",
              not has("red-observed") and "no test-runner report in the output" in b.tail()
              and "NOT counted as a RED" in ctx(out) and "re-run it quieter" in ctx(out),
              b.tail() + " | " + repr(out))
        b.run("pre-write", write(R, [("Update", "payments.py")]))
        check("R1b ...so the write after it is still a violation",
              "VIOLATION" in b.tail(), b.tail())

        seg("R2-R4 report shapes")
        b.reset_state()
        b.run("observe-test", shell(
            R, "python -m pytest", 2,
            text="=========================== ERRORS ===========================\n"
                 "Interrupted: 1 error during collection"))
        check("R2 a collection error (exit 2) counts as the RED it is",
              "RED observed (exit 2)" in b.tail(), b.tail())

        # Copilot replaces a very long output with a 500-character preview (84.8).
        b.reset_state()
        b.run("observe-test", shell(
            R, "python -m pytest -s", 1,
            text="Output too large to read at once (1.3 MB). Saved to: C:\\t\\o.txt\n"
                 "Preview (first 500 chars):\nfiller line ....\n"))
        check("R3 a report cut off by Copilot's preview counts no RED",
              not has("red-observed"), b.tail())

        b.reset_state()
        b.run("observe-test", shell(R, "python -m pytest", 1,
                                    text="\x1b[31m=====\x1b[0m FAILURES =====\r\nboom"))
        check("R4 the report is matched with ANSI codes and CRLF removed",
              has("red-observed"), b.tail())

        seg("R5 invalid report pattern")
        bad = Bench(os.path.join(base, "badpattern"),
                    guard_src.replace("{{TEST_REPORT_PATTERN}}", "([unclosed"))
        bad.ctl = ctl
        if b.path:
            bad.path = b.path
        bad.run("observe-test", shell(bad.root, "python -m pytest", 1))
        check("R5 an invalid report pattern: exit 0, no RED, a GUARD ERROR logged",
              bad.rc == 0 and not os.path.exists(os.path.join(bad.state, "red-observed"))
              and any("TEST_REPORT_PATTERN is not a valid" in l for l in bad.loglines()),
              repr(bad.loglines()[-2:]))

        seg("N1 commands that only name the runner")
        # N: commands that name the runner without running it (84.4(1)). Their
        # SUCCESS was the worse defect: a GREEN with no test run at all.
        for c in ("cat pytest.ini", "grep pytest pyproject.toml",
                  "sed -n 1,5p pytest.ini", "git log --grep pytest",
                  "gh api repos/pytest-dev/pytest/releases/latest",
                  "Get-Content pytest.ini", "pip install pytest",
                  "python -m pip install pytest", "uv add --dev pytest",
                  "PYTHONPATH=. cat pytest.ini", r"C:\Git\usr\bin\cat.exe pytest.ini",
                  "git commit -F - <<'EOF'\nfeat: pay\n\nGREEN: pytest -q passes\nEOF",
                  "python scripts/note.py <<'EOF'\nGREEN: pytest -q passes\nEOF",
                  'python scripts/note.py "RED: pytest -q"'):
            b.reset_state()
            o1 = b.run("observe-test", shell(R, c, 0))
            o2 = b.run("observe-test", shell(R, c, 1))
            check("N1 %r counts neither GREEN nor RED, silently" % c,
                  not has("green-observed") and not has("red-observed")
                  and o1 == "" and o2 == ""
                  and not [l for l in b.loglines() if "new session" not in l],
                  repr(b.loglines()))

        seg("N2 real runs through wrappers")
        for c in ("uv run pytest -q", "python -m pytest -q", "env CI=1 pytest -q",
                  r"C:\proj\.venv\Scripts\pytest.exe -q"):
            b.reset_state()
            b.run("observe-test", shell(R, c, 0))
            check("N2 a real run through %r still counts" % c, has("green-observed"),
                  b.tail())

        seg("X exempt pattern")
        # X: the exempt pattern (84.7 ruling 6).
        b.reset_state()
        b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "tools/measure_recall.py")]))
        check("X1 a write under GUARD_EXEMPT_PATTERN is not denied, and is logged exempt",
              out == "" and not has("prod-write-observed")
              and "exempt from the guard" in b.tail(), b.tail() + " | " + repr(out))
        out = b.run("pre-write", write(R, [("Update", "playwright.config.py")]))
        check("X2 a config file is exempt the same way",
              out == "" and "exempt from the guard" in b.tail(), b.tail())
        out = b.run("pre-write", write(R, [("Update", ".ua/tmp/build_batch.py")]))
        check("X3 the graph tool's directory is exempt in every project",
              out == "" and "exempt from the guard" in b.tail(), b.tail())
        b.run("pre-write", write(R, [("Update", "tools/tests/test_measure.py")]))
        check("X4 a test under an exempt directory is not a test edit either",
              not has("last-test-edit"), b.tail())
        n = len(b.loglines())
        b.run("pre-write", write(R, [("Update", "tools/README.md")]))
        check("X5 an exempt non-source file stays silent", len(b.loglines()) == n,
              b.tail())
        out = b.run("pre-write", write(R, [("Update", "src/payments.py")]))
        check("X6 code outside the pattern is still guarded",
              '"permissionDecision":"deny"' in out, repr(out))
        out = b.run("pre-write", write(R, [("Update", os.path.join(R, "tools", "x.py"))]))
        check("X7 an absolute in-repo path is reduced before the exempt test",
              out == "" and "exempt from the guard" in b.tail() and b.tail().endswith(": tools/x.py"), b.tail())

        seg("E non-ASCII deny message")
        # E: the deny message's bytes survive (a text-mode read made mojibake, 84.8).
        b.reset_state()
        b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "src/café.py")]))
        try:
            reason = json.loads(out).get("permissionDecisionReason") or ""
        except ValueError:
            reason = ""
        check("E1 a non-ASCII path reaches the deny message intact", "café.py" in reason,
              repr(out[:200]))
        b.reset_state()
        b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "src/日本.py")]))
        try:
            reason = json.loads(out).get("permissionDecisionReason") or ""
        except ValueError:
            reason = ""
        check("E2 a path outside cp1252 is still denied, named intact",
              "日本.py" in reason, repr(out[:200]) + " | " + b.tail())

        # --- SDLC state (FEATURE_PLAN.md 89.4): off / paused stand down; absent and
        # an unknown word guard as before -------------------------------------------
        sfile = os.path.join(R, ".git", "sdlc-state")

        def put_state(text):
            io.open(sfile, "w", encoding="utf-8", newline="\n").write(text)

        def drop_state():
            if os.path.exists(sfile):
                os.remove(sfile)

        seg("37a absent state file")
        b.reset_state()
        drop_state()
        b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "pay.py")], sid="s37a"))
        out2 = b.run("observe-test", shell(R, "pytest -q", 0, sid="s37a"))
        check("37a an absent state file guards as before; the notice rides the first "
              "observe-test output, once",
              "permissionDecision" in out and "no SDLC state file" in out2
              and "GREEN counted" in out2
              and "no SDLC state file" not in b.run("observe-test", shell(R, "pytest -q", 0, sid="s37a")),
              repr((out, out2)))

        seg("37b off stands down")
        put_state("off\n")
        b.reset_state()
        b.arm_deny()
        o1 = b.run("pre-write", write(R, [("Update", "pay.py")]))
        o2 = b.run("pre-write", write(R, [("Update", "tests/test_pay.py")]))
        o3 = b.run("observe-test", shell(R, "pytest -q", 0))
        o4 = b.run("stop-check", stop(R))
        check("37b off stands down: no deny, no notice, nothing recorded, a clean stop",
              o1 == o2 == o3 == o4 == "" and b.rc == 0
              and not os.path.exists(os.path.join(b.state, "prod-write-observed"))
              and not os.path.exists(os.path.join(b.state, "last-test-edit"))
              and not os.path.exists(os.path.join(b.state, "green-observed"))
              and [l for l in b.loglines() if "new session" not in l] == [],
              repr((o1, o2, o3, o4, b.loglines())))

        seg("37c paused")
        put_state("paused\nstage: slice\nsince: 2026-10-24T14:02Z\nreason: bump\n")
        b.reset_state()
        b.arm_deny()
        o1 = b.run("pre-write", write(R, [("Update", "pay.py"), ("Update", "tests/test_pay.py")]))
        o2 = b.run("observe-test", shell(R, "pytest -q", 0))
        o3 = b.run("observe-test", shell(R, "pytest -q", 0))
        check("37c paused stands down, logs the unguarded production write, speaks once",
              "permissionDecision" not in o1 and o1 == ""
              and any("paused: unguarded production write: pay.py" in l for l in b.loglines())
              and "SDLC paused since 2026-10-24T14:02Z (bump)" in o2
              and "re-enters slice" in o2 and o3 == ""
              and not os.path.exists(os.path.join(b.state, "prod-write-observed"))
              and not os.path.exists(os.path.join(b.state, "last-test-edit"))
              and not os.path.exists(os.path.join(b.state, "green-observed")),
              repr((o1, o2, o3, b.loglines())))

        seg("37d an unrecognized state word")
        put_state("pausd\n")
        b.reset_state()
        b.arm_deny()
        out = b.run("pre-write", write(R, [("Update", "pay.py")]))
        check("37d an unrecognized state word guards (a typo never disarms)",
              "permissionDecision" in out and "DENY production write" in b.tail(), repr(out))
        drop_state()

        seg("P pattern rows parse", always=True)
        # P: pattern values are pasted into `case` arms unquoted, so a space is a syntax
        # error that Copilot reads as deny-everything (bench, 2026-10-19). Every row the
        # recipe offers setup must parse; the spaced control proves the probe bites.
        rows = recipe_pattern_rows()
        bad = [r[0] for r in rows if not sh_parses(guard_src, r[1], r[2], base)]
        check("P1 every pattern row in the recipe's table instantiates into a script sh -n accepts",
              len(rows) >= 6 and not bad, "rows=%d unparsable=%r" % (len(rows), bad))
        check("P2 ...and a spaced TEST_CMD_PATTERN does not (the probe bites)",
              not sh_parses(guard_src, "tests/*", "*node *test*", base))
        # The exempt pattern is a case arm too: an EMPTY value is a syntax error that
        # Copilot reads as deny-everything, so setup never writes one (84.7 ruling 6).
        check("P3 the recipe's exempt default parses, and an empty exempt value does not",
              sh_parses(guard_src, "tests/*", "*pytest*", base,
                        exempt="*.config.*|.*|tools/*|scripts/*")
              and not sh_parses(guard_src, "tests/*", "*pytest*", base, exempt=""))

        return failed
    except _FirstFailure:
        return failed
    finally:
        rmtree(base)


MUTATIONS = [
    ("drop the second candidate root (reintroduces the §72 defect: an absolute "
     "in-repo path stops matching whenever the shell's pwd flavour differs from the "
     "CLI's, so the guard skips every write reported that way)",
     lambda s: s.replace(
         '  slash "$(cd "$SDLC_REPO_ROOT" 2>/dev/null && pwd -W 2>/dev/null)"; SDLC_C2=${r%/}',
         '  SDLC_C2=""')),
    ("name a worktree's licence in WSL mount form (the agent's tools cannot write "
     "/mnt/d/... - they take drive paths)",
     lambda s: s.replace(
         '  case "$LIC" in "$wm"/?/*) LIC=$(printf',
         '  case "$LIC" in "@@never@@"/?/*) LIC=$(printf')),
    ("drop the WSL mount candidate (the 0.28.1 fix's blind route: under WSL bash "
     "every absolute write is 'outside the repository' - FEATURE_PLAN.md 78.7)",
     lambda s: s.replace(
         '  slash "$wroot"; SDLC_C3=${r%/}',
         '  SDLC_C3=""')),
    ("drop the compound-command check (reintroduces the D3 false-GREEN defect)",
     lambda s: s.replace('*";"*|*"&"*|*"|"*)', '*"@@never@@"*)')),
    ("regress the separator list to the doubled-only 0.18.0 forms (a single '&' "
     "slips through again)",
     lambda s: s.replace('*";"*|*"&"*|*"|"*)', '*";"*|*"&&"*|*"||"*|*"|"*)')),
    ("drop the session reset (observations leak across sessions)",
     lambda s: s.replace(
         'if [ -n "$SID" ] && [ "$SID" != "$prev" ]; then',
         'if false; then')),
    ("key the session on sessionId alone (every sub-agent dispatch clears the "
     "parent's red, green and both licences - FEATURE_PLAN.md 110.2)",
     lambda s: s.replace('o=[d.get("parentAgentId") or d.get("sessionId") or ""]',
                         'o=[d.get("sessionId") or ""]')
                .replace('const o=[d.parentAgentId||d.sessionId||""];',
                         'const o=[d.sessionId||""];')),
    ("run the stop check on a sub-agent's own stop (it is blocked for the parent's "
     "unfinished cycle, at every dispatch)",
     lambda s: s.replace('if [ -n "$SUB" ]; then', 'if false; then')),
    ("deny on the guard's own parse failure (violates criterion D5)",
     lambda s: s.replace(
         '  exit 0\nfi\n\nrest=$F',
         '  printf \'%s\\n\' \'{"permissionDecision":"deny",'
         '"permissionDecisionReason":"guard error"}\'\n  exit 0\nfi\n\nrest=$F')),
    ("classify by source glob before test pattern (the defect ENF.2 predicted)",
     lambda s: s.replace(
         'case "$n" in {{TEST_PATH_PATTERN}}) test_touched=1; ntest=$((ntest + 1)); '
         'tfile="$SDLC_REPO_ROOT/$n"; tseen="$tseen$n$NL"; '
         'continue ;; esac',
         'case "$b" in {{SOURCE_GLOB}}) prod="$prod $p"; continue ;; esac')),
    ("never stand down on stop_hook_active (fights the documented block cap)",
     lambda s: s.replace('if [ "$ACTIVE" = "true" ]; then', 'if false; then')),
    ("word-split the path list (a path with a space becomes two paths)",
     lambda s: s.replace("while IFS= read -r p; do", "for p in $PATHS; do")
                .replace("    done <<PATHLIST\n$PATHS\nPATHLIST", "    done")),
    ("drop the test-edit requirement (reintroduces the G1 hole 31.18 found in the field)",
     lambda s: s.replace(
         '[ -f "$S/red-observed" ] && [ -f "$S/last-test-edit" ] && '
         '[ "$S/red-observed" -nt "$S/last-test-edit" ]',
         '[ -f "$S/red-observed" ]')),
    # Both anchors below were RE-POINTED at 0.28.1, when the §72 fix replaced the
    # single `case` with a two-candidate loop. The suite reported them STALE rather
    # than counting them caught, which is the only reason these two defect classes
    # did not silently lose their coverage.
    ("charge out-of-repo writes as production (a session scratchpad costs the same "
     "license as an edit to the module guarding the database)",
     lambda s: s.replace(
         '          /*|?:/*)\n'
         '            log "write outside the repository - not production source: $p"\n'
         '            continue ;;\n',
         '')),
    ("drop the repo-relative reduction (an absolute path to tests/conftest.py is "
     "charged as a production write - this dialect's live misclassification)",
     lambda s: s.replace(
         '              "$c"/*) rel=${n#"$c"/} ;;\n'
         '              *) k=$(( ${#c} + 1 )); pat=""\n'
         '                 while [ "$k" -gt 0 ]; do pat="$pat?"; k=$((k - 1)); done\n'
         '                 rel=${n#$pat} ;;\n',
         '')),
    ("drop the reduction's other-case fallback (Windows reports the root in either "
     "case; a path whose root differs in case from the hook's falls outside the "
     "repository and is guarded as nothing)",
     lambda s: s.replace(
         '              *) k=$(( ${#c} + 1 )); pat=""\n'
         '                 while [ "$k" -gt 0 ]; do pat="$pat?"; k=$((k - 1)); done\n'
         '                 rel=${n#$pat} ;;\n',
         '')),
    ("match the runner against the raw command text (a commit message quoting the "
     "RED command counts as a test run)",
     lambda s: s.replace('    case "$PROBE" in', '    case "$CMD" in')),
    ("trust any cwd when SDLC_REPO_ROOT is unset (state written to unrelated dirs)",
     lambda s: s.replace('  [ -e .git ] || exit 0\n', '')),
    ("test for a .git DIRECTORY again (a linked worktree, whose .git is a file, "
     "disarms the guard in silence - FEATURE_PLAN.md 78)",
     lambda s: s.replace('  [ -e .git ] || exit 0\n', '  [ -d .git ] || exit 0\n')),
    ("keep state under the root's literal .git (a worktree's state has nowhere to go)",
     lambda s: s.replace('S="$GD/sdlc-tdd"', 'S="$SDLC_REPO_ROOT/.git/sdlc-tdd"')),
    ("drop the pinned-root fallback (a harness pinning a bare directory guards nothing, "
     "silently - the 0.31.1 regression an adopter's own tests caught)",
     lambda s: s.replace(
         '[ -z "$GD" ] && [ ! -e "$SDLC_REPO_ROOT/.git" ] && GD="$SDLC_REPO_ROOT/.git"\n', '')),
    ("resolve a relative gitdir against the cwd instead of the root",
     lambda s: s.replace('*) g="$1/$g" ;;', '*) ;;')),
    ("guard nothing in silence when the git dir cannot be resolved at stop",
     lambda s: s.replace('  if [ "$MODE" = "stop-check" ] && ! printf', '  if false && ! printf')),
    ("re-silence the compound refusal (the 2026-08-08 field defect: the session "
     "thrashes and probes instead of complying)",
     lambda s: s.replace('        emit_context "TDD ordering: that test run was NOT counted',
                         '        : "TDD ordering: that test run was NOT counted')),
    ("drop the green requirement from either license (a bare declaration "
     "licenses with no gate behind it)",
     lambda s: s.replace(
         '{ [ -f "$S/refactor-license" ] || [ -f "$S/close-out-license" ]; } '
         '&& [ -f "$S/green-observed" ]',
         '{ [ -f "$S/refactor-license" ] || [ -f "$S/close-out-license" ]; }')),
    ("never revoke the refactor license on a test edit (the window outlives the "
     "cycle it was declared for)",
     lambda s: s.replace('        rm -f "$S/refactor-license" 2>/dev/null\n', '')),
    ("revoke the CLOSE-OUT license on a test edit too (close-out's own mandated "
     "order becomes unexecutable again - FIELD_REPORT_2026-09-01 finding 1)",
     lambda s: s.replace(
         '      if [ -f "$S/close-out-license" ]; then\n        k=0\n',
         '      if [ -f "$S/close-out-license" ]; then\n'
         '        rm -f "$S/close-out-license" 2>/dev/null\n        k=0\n')),
    ("stop counting the test edits a close-out license survives (a license held "
     "open past its step goes silent)",
     lambda s: s.replace(
         'log "close-out license SURVIVED a test edit ($k this session)',
         'log "close-out license survived ($k)')),
    ("log a close-out write as a refactor one (the two licenses stop being "
     "distinguishable in review)",
     lambda s: s.replace(
         '        if [ -f "$S/close-out-license" ]; then which=close-out; else which=refactor; fi\n',
         '        which=refactor\n')),
    ("leak either license across sessions (survives the new-session clear)",
     lambda s: s.replace(
         'rm -f "$S/red-observed" "$S/green-observed" "$S/last-test-edit" '
         '"$S/refactor-license" "$S/close-out-license" "$S/close-out-survivals" '
         '"$S/prod-write-observed" "$S/seen-writes" "$S/reported-writes" "$S/outside-early" "$S/state-spoken" 2>/dev/null',
         'rm -f "$S/red-observed" "$S/green-observed" "$S/last-test-edit" '
         '"$S/prod-write-observed" "$S/seen-writes" "$S/reported-writes" 2>/dev/null')),
    ("drop G2's session scoping (the stop guard binds planning and docs sessions "
     "again)",
     lambda s: s.replace(
         'if [ ! -f "$S/prod-write-observed" ] && [ ! -f "$S/last-test-edit" ]; then',
         'if false; then')),
    ("arm the stop guard from a denied write (a rule about writes enforced against "
     "a session that made none)",
     lambda s: s.replace(
         '      elif [ -f "$S/deny-enabled" ]; then\n'
         '        log "DENY production write without observed red: $prod"',
         '      elif [ -f "$S/deny-enabled" ]; then\n'
         '        touch "$S/prod-write-observed" 2>/dev/null\n'
         '        log "DENY production write without observed red: $prod"')),
    ("re-silence the counted GREEN observation (the state machine goes invisible "
     "on the success side again - FEATURE_PLAN.md 44)",
     lambda s: s.replace('emit_context "TDD ordering: GREEN counted',
                         ': "TDD ordering: GREEN counted')),
    ("re-silence the counted RED observations, both variants (ditto)",
     lambda s: s.replace('emit_context "TDD ordering: RED counted',
                         ': "TDD ordering: RED counted')),
    ("let a cosmetic write arm the stop guard (a comment fix demands a green - "
     "82.9 ruling 2)",
     lambda s: s.replace('        log "OK production write (cosmetic: $cos): $prod"',
                         '        touch "$S/prod-write-observed" 2>/dev/null\n'
                         '        log "OK production write (cosmetic: $cos): $prod"')),
    ("read any classifier output as the verdict (a real edit, or a crash that "
     "printed, waves through)",
     lambda s: s.replace('if [ "$crc" = 0 ]; then cos=', 'if [ -n "$cout" ]; then cos=')),
    ("consult the classifier on an already licensed write (cost on every write, and "
     "a licensed write logged as something else)",
     lambda s: s.replace('if [ -z "$ok" ] && [ "$nprod" = 1 ] && [ -n "$JP" ]',
                         'if [ "$nprod" = 1 ] && [ -n "$JP" ]')),
    ("never record an editor write as seen (every editor write reads as a shell "
     "write at stop)",
     lambda s: s.replace('        printf \'%s\' "$prel" >> "$S/seen-writes"', '        :')),
    ("never ask at a file's first editor write (a heredoc-written test, touched once "
     "through the editor, is never reported - field reports 12 and 13)",
     lambda s: s.replace('  ow=$(outside_writes)\n  [ -n "$ow" ] || return 0\n',
                         '  ow=""\n  [ -n "$ow" ] || return 0\n')),
    ("hold the early files and never report them at stop",
     lambda s: s.replace('      [ -z "$early" ] || outside="${outside:+$outside$NL}$early"\n',
                         '      :\n')),
    ("record a DENIED write as seen (its shell retry goes unreported)",
     lambda s: s.replace('if [ -n "$ok" ] || [ ! -f "$S/deny-enabled" ]; then',
                         'if true; then')),
    ("compare by presence, not content (restored bytes, and a file dirty before the "
     "session, report)",
     lambda s: s.replace('if ($1 != was) print $2', 'print $2')),
    ("charge every commit since the start's HEAD to the session (a merge of older "
     "work reports)",
     lambda s: s.replace('--no-merges --since=@"$t0" ', '--no-merges ')),
    ("miss what the session committed (a shell write, then a commit, hides it)",
     lambda s: s.replace('    st="$st$NL$(sdlc_git log', '    : "$st$NL$(sdlc_git log')),
    ("report outside writes to the log only, even armed",
     lambda s: s.replace('      [ -n "$said" ] && emit_block "$said"\n      exit 0',
                         '      exit 0')),
    ("report the same files at every stop",
     lambda s: s.replace('      printf \'%s\\n\' "$outside" >> "$S/reported-writes"',
                         '      :')),
    ("charge exempt paths as code",
     lambda s: s.replace('  case "$1" in .ua/*|.understand-anything/*|{{GUARD_EXEMPT_PATTERN}}) '
                         'return 1 ;; esac\n', '')),
    ("never ask the classifier about a test edit (a format fix after the red stales "
     "it - field report 11, finding 4)",
     lambda s: s.replace('if [ -n "$test_touched" ] && [ "$ntest" = 1 ]',
                         'if false && [ "$ntest" = 1 ]')),
    ("ask the classifier about every test edit (nothing at stake still pays for it)",
     lambda s: s.replace(' || [ -f "$S/refactor-license" ]; }; then',
                         ' || true; }; then')),
    ("ask about a test edit only under a live red (a cosmetic edit still revokes the "
     "refactor licence)",
     lambda s: s.replace(' || [ -f "$S/refactor-license" ]; }; then', '; }; then')),
    ("count any failing exit as a RED (a wrapper's failure licenses a production "
     "write - sdlc-kit#16)",
     lambda s: s.replace('elif [ "$REPORT" != "1" ]; then', 'elif false; then')),
    ("match the report against the raw output (colour codes split the marker)",
     lambda s: s.replace('u=re.sub(r"\\x1b\\[[0-9;]*[A-Za-z]","",t).replace(chr(13)+chr(10),chr(10))',
                         'u=t')),
    ("let an invalid report pattern crash the parser (the guard goes blind)",
     lambda s: s.replace('except re.error:\n    o.append("E")',
                         'except KeyError:\n    o.append("E")')),
    ("read a heredoc's body as the command (the commit recipe records a false GREEN)",
     lambda s: s.replace('case "$PROBE" in *"<<"*) exit 0 ;; esac', '')),
    ("count read-only commands that name the runner (cat/grep/git record a GREEN)",
     lambda s: s.replace('""|cat|type|more|', '""|')),
    ("count package-manager installs (`uv add pytest` records a GREEN)",
     lambda s: s.replace('case "$2" in install|i|add|', 'case "$2" in never|')),
    ("count `python -m pip` (an install records a GREEN)",
     lambda s: s.replace('[ "$3" = "pip" ] && exit 0', '[ "$3" = "never" ] && exit 0')),
    ("judge a NAME=value prefix as the executable",
     lambda s: s.replace('(w[i]=="env" or re.match(r"[a-z_][a-z0-9_]*=",w[i]))', 'w[i]=="env"')),
    ("keep the .exe on the executable (a Windows path to cat counts)",
     lambda s: s.replace('exe=${exe%.exe}; ', '')),
    ("drop the always-on graph-directory exemption",
     lambda s: s.replace('case "$n" in .ua/*|.understand-anything/*|{{GUARD_EXEMPT_PATTERN}})',
                         'case "$n" in {{GUARD_EXEMPT_PATTERN}})')),
    ("ignore the project's exempt pattern",
     lambda s: s.replace('case "$n" in .ua/*|.understand-anything/*|{{GUARD_EXEMPT_PATTERN}})',
                         'case "$n" in .ua/*|.understand-anything/*)')),
    ("write the parser's fields in the locale's encoding (a non-cp1252 path crashes "
     "the parser and the write goes unguarded)",
     lambda s: s.replace('sys.stdout.buffer.write(("\\n".join(o)+"\\n").encode("utf-8"))',
                         'sys.stdout.write("\\n".join(o)+"\\n")')),
    ("pass the deny message through an 8-bit encoding (a path outside latin-1 arrives "
     "as question marks - the successor of the text-mode read that made mojibake)",
     lambda s: s.replace('"permissionDecisionReason":os.environ.get("SDLC_MSG","")',
                         '"permissionDecisionReason":os.environ.get("SDLC_MSG","")'
                         '.encode("latin-1","replace").decode("latin-1")')),
    ("end the parser's lines with CRLF (what a text-mode write does on Windows python; "
     "jr no longer strips the CR, so the cases must see it)",
     lambda s: s.replace('sys.stdout.buffer.write(("\\n".join(o)+"\\n").encode("utf-8"))',
                         'sys.stdout.buffer.write(("\\r\\n".join(o)+"\\r\\n").encode("utf-8"))')),
    ("remove the SDLC-state stand-down (every `off` and `paused` case must fail)",
     lambda s: s.replace('case "$STATE" in off) exit 0 ;; paused) [ "$MODE" = "pre-write" ] || exit 0 ;; esac',
                         ':')),
    ("widen the stand-down to an absent state file (a fresh clone silently disarms)",
     lambda s: s.replace('case "$STATE" in off) exit 0 ;;',
                         'case "$STATE" in off|"") exit 0 ;;')),
]


def main():
    src = io.open(TPL, encoding="utf-8", newline="").read()

    rc = 0

    # The guard ships two parser dialects and picks one at run time. Both get the whole
    # suite: a dialect that is never exercised is a dialect that is not proven, and the
    # two must agree case for case or they have drifted.
    #
    # The two passes are independent - each is its own temp bench under its own PATH -
    # so they run concurrently, each buffering its lines, printed in dialect order.
    # Each pass also traces, per segment, the guard lines its calls executed: that is
    # what the mutation pass below aims with.
    def dialect_pass(name):
        lines, ran, cov = [], [], Coverage()
        failed = guarded("unit pass [%s]" % name, [], unit, src, counter=ran,
                         parser=name, emit=lines.append, cov=cov)
        return lines, ran, failed, cov

    covs = []
    print("%s unit passes started" % stamp(), flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        dialects = [(name, pool.submit(dialect_pass, name) if PARSER_DIRS.get(name)
                     else None) for name in ("python", "node")]
        for name, fut in dialects:
            if fut is None:
                print("=== unit pass [%s] === SKIPPED - not installed on this machine, so "
                      "this dialect is UNPROVEN here\n" % name)
                rc = 1
                continue
            lines, ran, failed, cov = fut.result()
            covs.append(cov)
            print("=== unit pass [%s] ===" % name)
            print("\n".join(lines))
            print("\n%s %d cases, %s\n" % (
                stamp(), len(ran),
                "all passed" if not failed else "FAILED: " + "; ".join(failed)),
                flush=True)
            if failed:
                rc = 1

    # The coverage the unit passes traced, merged across dialects: segment order, which
    # segments always run, and the guard lines each one reached.
    # Traced lines are mapped to their owning command too, so both sides of the
    # comparison below speak in the same line numbers.
    own = owners(src.splitlines())
    order, always, reached = [], {}, {}
    for cov in covs:
        for name, alw in cov.order:
            if name not in always:
                order.append(name)
                always[name] = alw
            reached.setdefault(name, set()).update(
                own[l - 1] for l in cov.lines.get(name, ()) if l <= len(own))
    traced = sorted(set().union(*reached.values())) if reached else []

    def neighbours(changed):
        """A changed line the trace never names - a `case` pattern, a keyword - is
        charged to its nearest traced neighbours on either side: the arm's body is
        what runs when the pattern matches, the command before the construct is what
        runs when it is reached at all (measured 2026-10-24: both compound-command
        mutations edit a pattern line and fell to the full suite without this)."""
        out = set(changed)
        for l in changed:
            if l in traced:
                continue
            i = bisect.bisect_left(traced, l)
            if i > 0:
                out.add(traced[i - 1])
            if i < len(traced):
                out.add(traced[i])
        return out
    print("%s coverage: %d segments, %d distinct guard lines reached by some case"
          % (stamp(), len(order), len(set().union(*reached.values()) if reached else ())),
          flush=True)

    # Mutations exercise the guard's shell logic, which sits above the parser choice, so
    # they run once under the ambient PATH rather than once per dialect.
    #
    # Each mutation needs ONE failing check, and the mutations are independent - each
    # unit() run is its own temp bench. Each stops at its first failing check, runs the
    # segments that reach its changed lines first and the whole suite only if none of
    # them fails, and they run concurrently; nothing here is timed. TDDGUARD_JOBS=1
    # runs them serially.
    jobs = max(1, int(os.environ.get("TDDGUARD_JOBS", "8")))
    print("%s === mutation pass (%d mutations; the unit suite must catch each; %d at a "
          "time, covering segments first, first failing check named) ==="
          % (stamp(), len(MUTATIONS), jobs), flush=True)
    live = []
    for name, fn in MUTATIONS:
        mutated = guarded("mutation build: %s" % name, None, fn, src)
        if mutated is None:
            rc = 1
            continue
        if mutated == src:
            print("STALE    mutation no longer applies - update it: " + name)
            rc = 1
            continue
        live.append((name, mutated))
    def prove(name, mutated):
        """Targeted first, then - only if nothing targeted failed - the whole suite."""
        began = time.perf_counter()
        changed = neighbours(changed_lines(src, mutated, own))
        targets = [t for t in order if always[t] or reached.get(t, set()) & changed]
        aimed = [t for t in targets if not always[t]]
        caught, how = [], ""
        if aimed:
            caught = guarded("mutation (targeted): %s" % name, [], unit, mutated,
                             verbose=False, first_only=True, segments=set(targets))
            how = "targeted %d of %d segments" % (len(targets), len(order))
        if not caught:
            caught = guarded("mutation: %s" % name, [], unit, mutated,
                             verbose=False, first_only=True)
            how = ("NO case reaches its lines - full suite" if not aimed
                   else how + ", none failed - full suite")
        return caught, how, time.perf_counter() - began

    # Results print as they finish, not in list order, so each line's stamp is when its
    # verdict landed and a slow early mutation cannot hold the log silent. Each line
    # carries the mutation's own duration and how it was aimed, which is what sizes the
    # next run and shows the coverage map drifting.
    fell_back = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = {pool.submit(prove, name, mutated): name for name, mutated in live}
        spent = 0.0
        for done, fut in enumerate(concurrent.futures.as_completed(futures), 1):
            name = futures[fut]
            caught, how, took = fut.result()
            spent += took
            if "full suite" in how:
                fell_back.append(name)
            where = "%s [%d/%d] %5.0fs" % (stamp(), done, len(live), took)
            if caught:
                print("caught   %s %s\n           (by: %s; %s)" % (
                    where, name, "; ".join(caught), how), flush=True)
            else:
                print("SURVIVED %s %s  <-- the suite is blind to this (%s)"
                      % (where, name, how), flush=True)
                rc = 1
    if live:
        print("%s mutation pass: %d mutations, %.0fs of work, mean %.0fs each; "
              "%d needed the full suite" % (stamp(), len(live), spent,
                                             spent / len(live), len(fell_back)),
              flush=True)
        for name in fell_back:
            print("           full suite: " + name)

    if guarded.crashed:
        print("CRASHED passes: %s" % ", ".join(guarded.crashed))
        rc = 1
    print("\n%s %s" % (stamp(), "OK" if rc == 0 else "PROBLEMS ABOVE"))
    return rc


if __name__ == "__main__":
    sys.exit(main())
