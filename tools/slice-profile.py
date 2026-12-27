#!/usr/bin/env python3
"""Slice-session profile, read from Claude Code transcripts. A measurement, not a proof.

    python tools/slice-profile.py <transcript directory>

The directory is `~/.claude/projects/<slug>` of an adopting project. A slice session is a
transcript whose first command is /next-slice and that reaches /end-slice. Only main-thread
lines are read; a sub-agent's calls are not in the numbers.

What it prints (FEATURE_PLAN.md section 115 states the method and its limits):

  1. cost weight, calls and context by phase (orient / build / close-out), and wall time
  2. the close-out split by step group, at three markers the transcript carries
  3. the close-out's calls by the first tool of each call
  4. what enters the context in each phase, by source, in characters
  5. tool wall time by phase and source

A call is one model response, counted once by its message id: a response with three tool
calls is three transcript lines and one call. Cost is a weight in input-token units, not
dollars - input 1, cache write 1.25, cache read 0.1, output 5. Those ratios are assumed.
Orient ends at the first edit of a file other than the index; build ends at /end-slice.

The transcript's shape is undocumented and has changed before. A run that finds no slice
session says so and exits 1; it never prints a table of zeros as if it were a result.
"""
import glob
import json
import os
import re
import statistics
import sys
from collections import defaultdict
from datetime import datetime

WEIGHT = {"input": 1.0, "write": 1.25, "read": 0.1, "output": 5.0}
PHASES = ("orient", "build", "close")
GROUPS = ("steps 1-3", "steps 4-7", "steps 8-9", "step 10")
COMMAND = re.compile(r"<command-name>(/[\w:-]+)")
# A headless turn (`claude -p "/next-slice"`) carries no tag, and Git Bash rewrites a
# leading slash into a path before the CLI sees it: both still end in the command's name.
HEADLESS = re.compile(r"\s*\S*/(next-slice|end-slice)\b")


def stamp(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


class Hit:
    """The one method of a regex match the callers use."""
    def __init__(self, name):
        self.name = name

    def group(self, _):
        return self.name


def command_in(text):
    m = COMMAND.search(text)
    if m:
        return m
    m = HEADLESS.match(text)
    return Hit("/" + m.group(1)) if m else None


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text") or "" for b in content or [] if b.get("type") == "text")


def size_of(content):
    """Characters of a tool result, whatever shape it arrived in."""
    if isinstance(content, str):
        return len(content)
    n = 0
    for b in content or []:
        if isinstance(b, dict):
            n += len(b.get("text") or "") if b.get("type") == "text" else 0
        else:
            n += len(str(b))
    return n


def shell_source(cmd):
    c = cmd.lower()
    if re.search(r"gh (run|pr checks|pr view|workflow)|gh pr (create|merge)", c):
        return "shell: CI"
    if re.search(r"mutmut|mutat", c):
        return "shell: mutation"
    if re.search(r"pytest|npm (run )?test|pnpm .*test|vitest|jest|mvn|gradle", c):
        return "shell: tests"
    if re.search(r"ruff|mypy|eslint|tsc\b|lint", c):
        return "shell: lint and types"
    if re.search(r"sdlc-(state|close-out|impact|cosmetic)|plan-check|\.github/hooks", c):
        return "shell: kit helper"
    if re.search(r"\bgit (commit|add|push|tag|merge|checkout|switch|stash|restore|branch)", c):
        return "shell: git write"
    if re.search(r"\bgit\b", c):
        return "shell: git read"
    if re.search(r"spec/|project_index|claude\.md|testing\.md|\.claude/", c):
        return "shell: process files"
    return "shell: other"


def path_source(path):
    q = (path or "").replace("\\", "/").lower()
    if "project_index" in q:
        return "index"
    if "/spec/" in q or q.startswith("spec/"):
        return "spec"
    if ".claude/" in q or ".github/" in q:
        return "kit files"
    if q.endswith(".md"):
        return "other markdown"
    if "/tests/" in q or "/test" in q:
        return "tests"
    return "source"


def source_of(block):
    name = block.get("name")
    args = block.get("input") or {}
    if name in ("Bash", "PowerShell"):
        return shell_source(args.get("command") or "")
    if name == "Read":
        return "read: " + path_source(args.get("file_path"))
    if name in ("Edit", "Write", "NotebookEdit"):
        return "edit: " + path_source(args.get("file_path"))
    if name in ("Grep", "Glob"):
        return "search"
    if name in ("Agent", "Task"):
        return "sub-agent"
    return "tool: %s" % name


def read_session(path):
    """One slice session as a dict, or None when the transcript is not one."""
    rows = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("isSidechain") or d.get("type") not in ("user", "assistant"):
                continue
            if d.get("timestamp") and isinstance(d.get("message"), dict):
                rows.append(d)
    rows.sort(key=lambda d: d["timestamp"])

    first = None
    for d in rows:
        if d["type"] == "user":
            m = command_in(text_of(d["message"].get("content")))
            if m and m.group(1) != "/clear":
                first = m.group(1)
                break
    if first != "/next-slice":
        return None

    phase, group, closed = "orient", 0, False
    calls, order, pending = {}, [], {}
    entered = defaultdict(float)     # (phase, source) -> characters of tool output
    waited = defaultdict(float)      # (phase, source) -> seconds between call and result
    written = defaultdict(float)     # phase -> characters the model wrote as tool arguments
    idle, last_reply = 0.0, None
    start = end = None
    ctx_first_edit = ctx_close = None

    for d in rows:
        t = stamp(d["timestamp"])
        start = start or t
        end = t
        content = d["message"].get("content")
        if d["type"] == "user":
            results = [b for b in content if isinstance(b, dict)
                       and b.get("type") == "tool_result"] if isinstance(content, list) else []
            if results:
                for b in results:
                    hit = pending.pop(b.get("tool_use_id"), None)
                    if hit:
                        t0, src, ph = hit
                        waited[(ph, src)] += t - t0
                        entered[(ph, src)] += size_of(b.get("content"))
                continue
            m = command_in(text_of(content))
            if m and m.group(1) == "/end-slice":
                phase, closed = "close", True
            elif m and phase == "close" and m.group(1) not in ("/clear", "/next-slice"):
                phase = "after"
            elif not m and not d.get("isMeta"):
                entered[(phase, "the owner's messages")] += len(text_of(content))
            if last_reply and not d.get("isMeta"):
                idle += max(0.0, t - last_reply)
                last_reply = None
            if d.get("isMeta") and phase in PHASES:
                entered[(phase, "the command file")] += len(text_of(content))
            continue

        msg = d["message"]
        mid = msg.get("id") or d.get("uuid")
        usage = msg.get("usage") or {}
        uses = [b for b in content or [] if isinstance(b, dict) and b.get("type") == "tool_use"]
        sources = [source_of(b) for b in uses]
        size = ((usage.get("input_tokens") or 0) + (usage.get("cache_creation_input_tokens") or 0)
                + (usage.get("cache_read_input_tokens") or 0))
        here, here_group = phase, group
        if phase == "orient" and any(s.startswith("edit: ") and s != "edit: index" for s in sources):
            phase = "build"
            ctx_first_edit = ctx_first_edit or size
        if here == "close" and ctx_close is None and size:
            ctx_close = size
        for b in uses:
            cmd = (b.get("input") or {}).get("command") or "" if b.get("name") in ("Bash", "PowerShell") else ""
            if here == "close":
                if group == 0 and "set close-out" in cmd:
                    group = 1
                if group <= 1 and "git commit" in cmd and "docs: PROJECT_INDEX" not in cmd:
                    group = 2
                if group <= 2 and "git push" in cmd:
                    group = 3
        if mid not in calls:
            calls[mid] = {"phase": here, "group": here_group, "sources": [], "usage": usage,
                          "model": msg.get("model")}
            order.append(mid)
        call = calls[mid]
        call["sources"] += sources
        call["usage"] = usage or call["usage"]
        for b in uses:
            pending[b["id"]] = (t, source_of(b), call["phase"])
            written[call["phase"]] += len(json.dumps(b.get("input") or {}))
        last_reply = t

    if not closed:
        return None
    for mid in order:
        u = calls[mid]["usage"]
        i = u.get("input_tokens") or 0
        w = u.get("cache_creation_input_tokens") or 0
        r = u.get("cache_read_input_tokens") or 0
        o = u.get("output_tokens") or 0
        calls[mid].update(ctx=i + w + r, out=o,
                          c_write=w * WEIGHT["write"], c_read=r * WEIGHT["read"],
                          c_out=o * WEIGHT["output"],
                          cost=i * WEIGHT["input"] + w * WEIGHT["write"] + r * WEIGHT["read"]
                          + o * WEIGHT["output"])
    return {"calls": [calls[m] for m in order], "wall": end - start, "idle": idle,
            "entered": entered, "waited": waited, "written": written, "markers": group == 3,
            "ctx_first_edit": ctx_first_edit, "ctx_close": ctx_close}


def median(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else 0


def main(argv):
    if len(argv) != 2 or not os.path.isdir(argv[1]):
        sys.stderr.write(__doc__)
        return 2
    sessions = []
    for path in glob.glob(os.path.join(argv[1], "*.jsonl")):
        try:
            s = read_session(path)
        except (OSError, KeyError, TypeError, AttributeError) as e:
            sys.stderr.write("skipped %s: %s\n" % (os.path.basename(path), e))
            continue
        if s:
            sessions.append(s)
    n = len(sessions)
    if not n:
        print("no transcript here opens with /next-slice and reaches /end-slice - nothing measured")
        return 1

    totals = [sum(c["cost"] for c in s["calls"]) for s in sessions]
    print("slice sessions: %d" % n)
    print("per session, median: cost weight {:,.0f} - wall {:.1f} min - waiting on the owner {:.1f} min"
          .format(median(totals), median([s["wall"] for s in sessions]) / 60,
                  median([s["idle"] for s in sessions]) / 60))
    print("context, median: first call {:,.0f} - at the first edit {:,.0f} - at /end-slice {:,.0f}"
          .format(median([s["calls"][0]["ctx"] for s in sessions if s["calls"]]),
                  median([s["ctx_first_edit"] for s in sessions]),
                  median([s["ctx_close"] for s in sessions])))

    print("\n1. by phase")
    print("%-10s %6s %14s %10s %12s %11s %8s" % ("", "calls", "share of cost", "peak ctx",
                                                 "cache write", "cache read", "output"))
    for ph in PHASES:
        per = [[c for c in s["calls"] if c["phase"] == ph] for s in sessions]
        pool = [c for cs in per for c in cs]
        cost = sum(c["cost"] for c in pool) or 1
        print("%-10s %6.0f %13.0f%% %10s %11.0f%% %10.0f%% %7.0f%%" % (
            ph, median([len(cs) for cs in per]),
            100 * median([sum(c["cost"] for c in cs) / t for cs, t in zip(per, totals)]),
            "{:,.0f}".format(median([max([c["ctx"] for c in cs] or [0]) for cs in per])),
            100 * sum(c["c_write"] for c in pool) / cost,
            100 * sum(c["c_read"] for c in pool) / cost,
            100 * sum(c["c_out"] for c in pool) / cost))

    marked = [(s, t) for s, t in zip(sessions, totals) if s["markers"]]
    print("\n2. the close-out by step group (%d close-outs carry all three markers)" % len(marked))
    if marked:
        print("%-10s %6s %11s %14s" % ("", "calls", "tool calls", "share of cost"))
        for g, name in enumerate(GROUPS):
            per = [[c for c in s["calls"] if c["phase"] == "close" and c["group"] == g]
                   for s, _ in marked]
            print("%-10s %6.0f %11.0f %13.1f%%" % (
                name, median([len(cs) for cs in per]),
                median([sum(len(c["sources"]) for c in cs) for cs in per]),
                100 * median([sum(c["cost"] for c in cs) / t for cs, (_, t) in zip(per, marked)])))

    print("\n3. close-out calls by the first tool of each call, per slice")
    pool = defaultdict(lambda: [0, 0.0])
    single = many = 0
    for s in sessions:
        for c in s["calls"]:
            if c["phase"] != "close":
                continue
            key = c["sources"][0] if c["sources"] else "no tool: text only"
            pool[key][0] += 1
            pool[key][1] += c["cost"]
            single += len(c["sources"]) == 1
            many += len(c["sources"]) > 1
    cost = sum(v[1] for v in pool.values()) or 1
    for key, (k, c) in sorted(pool.items(), key=lambda kv: -kv[1][1])[:16]:
        print("  %-24s %5.1f calls %6.1f%% of close-out cost" % (key, k / n, 100 * c / cost))
    print("  calls with one tool call: %d - with more than one: %d" % (single, many))

    print("\n4. what enters the context, by source (characters per slice; tool output, the")
    print("   command text and the owner's messages - not the model's own writing)")
    for ph in PHASES:
        rows = defaultdict(float)
        for s in sessions:
            for (p, src), v in s["entered"].items():
                if p == ph:
                    rows[src] += v
        total = sum(rows.values()) or 1
        wrote = sum(s["written"][ph] for s in sessions) / n
        out = median([sum(c["out"] for c in s["calls"] if c["phase"] == ph) for s in sessions])
        print("  %s: %s characters in, %s written as tool arguments, %s output tokens (median)" % (
            ph, "{:,.0f}".format(total / n), "{:,.0f}".format(wrote), "{:,.0f}".format(out)))
        for src, v in sorted(rows.items(), key=lambda kv: -kv[1])[:10]:
            print("    %-24s %9s %5.0f%%" % (src, "{:,.0f}".format(v / n), 100 * v / total))

    print("\n5. tool wall time, minutes per slice (the ten largest)")
    waits = defaultdict(float)
    for s in sessions:
        for key, v in s["waited"].items():
            waits[key] += v
    for (ph, src), v in sorted(waits.items(), key=lambda kv: -kv[1])[:10]:
        print("  %-8s %-24s %6.2f" % (ph, src, v / n / 60))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
