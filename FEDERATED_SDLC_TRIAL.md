# Federated SDLC — pilot, evidence and release acceptance

**Status:** proposed pre-registration, NOT yet approved or executed. Companion to [FEDERATED_SDLC_HANDOFF.md](FEDERATED_SDLC_HANDOFF.md). Baseline: kit 0.45.0, main cd77db43c77d3aebaed3529d0b63a81d2d0dc8cf.

## 1. Hypothesis and comparison

An application coordination root makes cross-component changes (within or across Git repositories) easier to plan, adopt, verify and recover without degrading the local SDLC's human controls, TDD discipline or evidence. The incremental value is **application-level traceability, adoption and composed-system correctness**, not necessarily faster generation. A green test suite is not sufficient to prove this.

Compare (A) existing standalone kit in each repo plus ordinary manual coordination using GitHub and the owner's usual notes, versus (B) same kit, tools and owner with proposed federated workflow. If useful, add an unconstrained multi-agent baseline as an explicitly separate experiment; do not confuse its lack of local controls with federation's incremental value. Hold starting SHAs, requirements, environment, acceptance tests, model tier/budget and available human decisions constant. Use independent reset workspaces and comparable tasks; counterbalance order or record learning effect. A single pilot demonstrates feasibility, not a general productivity claim.

### Proposed test fixture

The original multi-repo fixture below is one of four topology variants; §8 defines the additional variants and is required for full support claims.

Three source repos plus coordinator:
- TypeScript web UI.
- Reporting API service (choose Java or Python per owner).
- Entitlements/notification dependency (choose a second language if useful).
- Coordinator houses integration harness, topology, contract pointers and synthetic fixture only.

No production data or credentials. Pilot behavior: user subscribes to a report; service checks permission, persists preference and exposes publication event/result; UI displays success or failure; verify denied/revoked permission and an unavailable downstream dependency. Choose whether to add a separate notification service later. Use existing local kit adoption in at least one repo and a previously unadopted repo with an honest red baseline in a separate adoption test. Seed initial app/product contracts and test fixtures independently of candidate implementation. Record exact repo SHAs, model CLI/version, OS/shell (include Windows Git Bash and a Linux CI runner where supported), dependencies, gate recipes and commands.

## 2. Pre-registration worksheet (owner approval required)

Record actual numbers, methodology and owner ruling before first measured run. The following thresholds are proposals, not existing requirements or measured figures.

| Metric | How measured | Proposed pass criterion |
|---|---|---|
| Application behavior | Independent acceptance tests, including negative cases | All required tests pass on exact final composition, no unexplained skips |
| Traceability | Enumerate all approved decision/behavior IDs and actual work packages and tests | 100% mapped to evidence or explicitly approved non-build outcome; no orphan IDs |
| Adoption integrity | Enumerate registered repos and actual adoption/decline/blocked evidence | Every repo classified correctly; zero unauthorized writes, overwrites or fabricated readiness |
| Governance | Audit all expected owner decisions, owner-typed boundaries and PR approvals | Zero bypass, forged approval or stale approval reuse |
| Evidence integrity | Reconcile every expected gate/check/commit/contract and negative case | All present and valid; no unobserved pass; all seeded stale or missing evidence rejected |
| Incremental value | Independent reviewer traces app behavior to code/test/PR and identifies blockers in A/B; record owner time and correctness | Proposed: B eliminates at least one manual reconciliation step that A demonstrably needs AND achieves equal or better trace correctness; owner agrees benefit justifies overhead. Owner may set a numerical time target before run. |
| Implementation quality | Blind diff review against same rubric: design, logging, error handling, security, test fidelity, maintainability; run hidden acceptance tests | No degradation on critical dimensions; no additional unresolved critical/high defects |
| Cost | Active human minutes, decision count, wall-clock, token/agent costs when observable; separate waiting and setup | Record all; proposed owner-approved cost ceiling before run. Missing cost is unmeasured, not zero. |
| Context and recovery | Fresh session restart using only durable files; inspect next step and current approvals | Resume correctly with no transcript dependence; compare loaded bytes and unnecessary context |

For timing report number of operations and actual measured denominators, not percentages from assumptions. Separate initial adoption cost from per-feature coordination cost. For quality comparisons capture independent test failures, mutation outcomes and review severity, not LOC or test count alone. File result for both arms even if failed. Do not silently modify requirements mid-run; record differences as separate variants.

## 3. Trial execution (manual before shipping)

1. Agree scope, metrics, allowed actions, reviewer roles, fixture, baseline and stopping criteria with owner. Write approved trial instrument and required outputs to disk.
2. Establish baseline app behavior and independent acceptance tests. Run standalone adoption and feature baseline. Preserve logs and artifact identifiers.
3. Reset to equivalent starting refs. Initialize coordinator and register repos; inspect/adopt participants using existing commands and human approvals. Reconcile actual merged adoption.
4. Plan application phase using owner interrogation, cross-repo read-only analysis, behavior mapping and contract approval. Commission local work packages manually, respecting local one-arc/slice rhythm and owner-typed commands.
5. Gather local phase evidence and exact candidate refs; integrate candidate composition. Include unchanged dependencies, check contracts and real user paths. Resolve conflicts through the appropriate owner; record reapproval where required.
6. Owner exercises app acceptance, approves merge sequence (subject to local approvals), then perform approved manual merges in sandbox; rebuild and verify actual merged composition. Stop on partial failure; prove recovery using separate fixture.
7. Run negative fixtures below. Distinguish synthetic proof of detection from a real-world field catch. If no real blocker or interruption occurs in the ordinary run, natural-path behavior remains unexercised.
8. Independent review; compare A/B measured results. Record actual owner judgment and decisions to keep, reshape, repeat or abandon. Do not publish a release merely because the fixture completed.

## 4. Acceptance and negative-case matrix

For each check record: unique ID, expected denominator, command, environment, fixture SHA, positive result, negative result/exit, observed log/evidence URI, disposition. If implementing a deterministic validator, mutate the validator to defeat the check and ensure the proof suite kills the mutation. Synthetic negative tests must not be counted as natural field catches. No production mutations.

| ID | Positive control | Negative specimen / required visible result |
|---|---|---|
| A01 | Standalone existing and new setup remain unchanged on both CLIs | Federation-only config absent: no extra required prompt/dependency or degraded local gate; if changed unexpectedly, regression fails |
| A02 | Valid registry of three accessible repos | Duplicate IDs, unknown dependency, wrong remote, invalid schema or escaped workspace path -> refuse before write |
| A03 | Existing adopter's version/owner config preserved | Dirty tree, declined update, conflicting local hooks or unapproved overwrite -> blocked and shown diff, no mutation |
| A04 | Honest baseline and verified setup on actual CLI | Inaccessible repo, missing hook or red baseline represented as ready -> rejection; red baseline recorded, stabilization handled locally |
| A05 | Retry same adoption proposal | Existing open/merged adoption PR -> reuse or no-op, not duplicate PR or reset |
| P01 | Every approved app decision/behavior mapped | Unmapped behavior, cited wrong part, missing required integration exit criterion -> plan check fails, missing spec shape fails closed |
| P02 | Valid acyclic prerequisite graph | Unknown package, cycle, stale plan revision -> blocked; runtime dependency cycle alone not rejected |
| P03 | Contract-approved consumer can use fixture before provider finishes | Implementation-required dependency not complete -> cannot mark package ready; mock green cannot prove real provider |
| P04 | Participant accepts exact commissioned scope with actual local authority | Revoked/stale approval, changed baseline cause/estimate/method or contradictory local decision -> re-derive and escalate, no scope skip |
| P05 | Independent local phase allowed | Concurrent conflicting commission to same repo -> explicit ownership blocker; no branch collision |
| G01 | Local TDD and close-out proofs preserved | Production write without valid observed RED, missing evidence record, unauthorized chained /end-slice -> existing guard/command behavior observed, no additional bypass |
| G02 | Owner decision recorded in main session | Agent-generated OWNER-DECIDED or missing identity/revision -> cannot satisfy halt |
| E01 | Expected named CI checks green at candidate SHA | Green unrelated run, old head, absent required check or run pending -> not ready; distinguish fail from unknown |
| E02 | Exact complete composition passes | Missing unchanged repo, contract digest, env/config or suite revision -> invalid manifest |
| E03 | Candidate evidence tied to current manifest | Modify participant head, contract or test environment -> dependent evidence invalidated and readiness withdrawn |
| E04 | Fresh-session reconcile after normal interruption | Simulate coordinator stop after PR creation or merge before ledger write -> re-read actual GitHub state, no duplicate action or false completion |
| E05 | Idempotent ledger update with expected revision | Stale writer / simultaneous edit -> reject or surface conflict, no lost update |
| I01 | Provider/consumer compatibility pass | Remove required response field or change event schema incompatible with consumer -> interface gate fails even if local unit suites green |
| I02 | Real user journey works across services | Route wrong service version, break auth propagation or revoke entitlement -> app test fails; synthetic fixtures only |
| I03 | Failure handling observed and logging conforms | Downstream timeout/retry produces duplicate subscription or missing error log -> appropriate app assertion fails |
| I04 | Owner acceptance scoped to exact composition | Changed candidate after owner acceptance or delegated run mislabeled as personal -> approval invalid/not accepted |
| R01 | Ordered compatible merges with local approvals | Required approval missing or second merge rejected -> stop unsafe remainder, record partial result and recovery decision |
| R02 | Rebuild actual merged candidate | Squash/rebase changes commit identity or deployed artifact differs -> old integration pass insufficient, reverify actual composition |
| R03 | Release status scoped to actual stage | Merged but no deployment evidence -> never labeled deployed; missing production permission -> no deployment attempt |
| S01 | Limited credentials and canonical repo allowlist | Malicious repository metadata/path/shell string or denied access -> refuse; no secret leakage or privilege escalation |

For the initial manual pilot, exercise the relevant cases with human checks and record the limitations; later deterministic controls must run their own positive/negative proofs. G01 in log-only guard mode means observed violation, not a claim of denial. Do not require a shipped check to deny if the actual owner-approved enforcement mode is observation. No automated release until R01–R03 are implemented/proven for that scope.

## 5. Deferred execution-model trial (separate authorization)

Read historical F3 trial (FEATURE_PLAN_HISTORY.md §14) before designing. Reuse lessons, do not repeat the failed slice-runner design. Initial federation ships no automated dispatch or parallel writes by virtue of this plan.

If owner later approves research, test single remote worker first, then independent cross-repository packages only (never parallel local slices under current rules). Use isolated repo-root sessions/worktrees, locally scoped credentials and a durable commission/result protocol. Required result shapes include done, blocked with verbatim owner question, failed/interrupted, done except out-of-boundary work, done with real decision deferred to a named future package (only if deferral explicitly approved). A design question stops the worker; main session resolves; no worker fabricates owner response. No persistent orchestrator context as source of truth. Local command boundary and manual close-out remain unless explicitly amended by owner and trial.

Pre-register incremental value against manual federation (not against no process), record human handoff time, total cost and verification quality. Require negative cases for:
- crash/restart before/after a side effect, stale lease and duplicate delivery;
- actual unresolved halt 3 delivered verbatim and resumed with durable scoped approval;
- two workers attempting same repo/branch and dependency invalidation during run;
- truncated or omitted gate evidence rejected; full underlying logs accessible;
- scope breach / unauthorized write, attempted merge without required local approval;
- change to upstream contract, no invalid downstream dispatch;
- owner-typed boundary not bypassed, model policy respected.

Engineered fixtures prove detection only; real trial events and catch criterion are separate. Mark naturally unexercised paths as such. No automated execution feature ships on a safety-only test or mixed/no owner value verdict. A trial can fail and close without any CHANGELOG entry.

## 6. Release and maintenance checklist

- Owner-approved canonical feature-plan batch, actual ripple census and decision records.
- Standalone local lifecycle and update behavior preserved; opt-in installation and compatibility matrix proven on supported CLIs.
- Canonical SDLC template and commands agree; project-specific facts in records, not kit-owned commands.
- Check names, installed paths, references and setup placeholders resolve; mode-specific files enumerated and installed only as intended.
- Existing proof suite plus new positive/negative/mutation proofs; /kit-check run on final code. Distinguish measured environment from another environment. All required checks observed; missing check fails release readiness.
- Version, changelog classification, staged-content manifest, archive completeness and install/upgrade proof follow current release procedure, only if a release is approved.
- Read field retro, keep audit clock per FEATURE_PLAN.md standing decisions: two eligible field arcs without confirmed catch -> deletion candidate, not automatic removal. Pre-register which arcs qualify and actual catch/value criteria for each new rule. Do not turn a proposal into a permanent record with no reader.
- No promotion, merge or tag without appropriate owner approval.

## 7. Results record (template, not populated)

Trial ID / date / owner / approved criteria revision:
Baseline and federated refs / environment / CLI and model:
Expected repositories, packages, decisions and gates (enumerated):
Measured results A and B / evidence links:
Synthetic negative cases results / natural field catches:
Unexercised paths / limitations / deviations:
Owner time, wall time, token/cost data and missing measures:
Independent review findings and dispositions:
Owner judgment (keep / reshape / repeat / abandon):
Next batch / actual owner approval reference:


---

## 8. Four-topology qualification (amendment to proposed trial)

See [handoff §11](FEDERATED_SDLC_HANDOFF.md#11-four-supported-application-models--topology-neutral-amendment). Keep one logical fixture and equivalent contracts/test journeys across the three coordinated models; compare each against its own current-kit/manual baseline, not against a topology with different complexity. The standalone fixture is a regression control, not an expectation that coordination adds value to one component. Owner approves pilot order, scope, cost and acceptance before execution.

| Fixture | Physical layout | Expected lifecycle |
|---|---|---|
| T0 standalone | One repository, one project at root | Unchanged setup, commands, single arc, single PR; no registry required |
| T1 monorepo | One repo containing UI/API/worker plus shared contract path | One root kit install, component enrollment/gates, one feature branch/PR grouping packages |
| T2 multi-repo | Dedicated coordinator and three source repositories | Managed root installs, one approved arc/PR per changed repository, ordered merges |
| T3 hybrid | Coordinator at monorepo root (UI/API/contracts), worker in separate repository | Two Git boundaries, same component graph, separate approved PRs where changed, exact composition verified |

A dedicated coordinator outside a participating monorepo is an additional placement variant of T3; qualify it explicitly before claiming that placement supported. Cover both Claude Code and Copilot CLI, New and Existing setup and upgrades, with actual measured hook environment and path behavior. State untested combinations in support matrix. Reuse existing A/P/G/E/I/R/S cases where applicable and mark topology-specific denominators, not blanket passes.

### Additional negative cases

| ID | Positive control | Negative specimen / required visible result |
|---|---|---|
| M01 | Three components discovered and enrolled with one root installation | Duplicate/nested installs or mistaken nested Git root -> detect and refuse or explicitly reconcile; no nested .git generated |
| M02 | Canonical repo-relative identity from root or nested working directory | Wrong cwd, traversal, symlink escape, ambiguous overlap or Windows case collision -> no misrouted operation |
| M03 | UI test failure licenses only scoped UI implementation under approved guard mode | API write with UI-only RED evidence -> denial or logged violation as configured, never valid API RED |
| M04 | Edited UI source routes to its actual gate/toolchain | Wrong gate returns green, missing interpreter or unclassified changed path -> visible uncovered/unknown and not ready |
| M05 | Shared contract/library edit selects provider and impacted consumers | Reverse dependency omitted, moved/deleted file or cross-component edit misclassified -> detected; conservative full relevant gate or blocker |
| M06 | Component baseline and coverage thresholds checked independently | API regression hidden by aggregate UI improvement -> repository/application readiness fails |
| M07 | Several packages share one monorepo branch and PR, whole-arc review covers all | Duplicate local arcs/PRs or out-of-scope changes -> reject or owner escalation; no parallel slice writes |
| M08 | Component records loaded on demand; root PROJECT_INDEX remains canonical | Conflicting component status or stale active scope after restart -> reconcile, no transcript dependence |
| M09 | Both CLI hook dialects route correct path, recipe and evidence with measured payloads | Wrong project root/worktree or unsupported shell/path -> diagnostic; no unobserved green; standalone unchanged |
| M10 | Monorepo candidate pins Git SHA once and maps all components | Missing unchanged component, mismatched SHA/artifact, stale contract or suite revision -> not ready |
| M11 | Hybrid integration spans component paths and remote repo; approvals are per actual repo/path policy | External PR head changed, required component owner approval missing or partial merge -> stale/blocked; no app completion |
| M12 | New component enrollment preserves existing component settings | Retry, dirty worktree or rejected enrollment -> no duplicate records or silent overwrite |

Measure gate selection accuracy against an independently enumerated changed-file/impact corpus, not merely the router's own output. Include same extension in different projects, distinct language/toolchain recipes, absolute and relative hook payloads, paths with spaces, multi-file edits, shared/root files and linked worktrees. Add negative/mutation proofs to the deterministic controls where implemented. One Git merge is not proof of atomic deployment. In early manual pilot label all unsupported hook behavior and manual substitutes; no claim of shipped monorepo support until the actual component-aware guard/gate/close-out path passes.

Release acceptance extends §6: publish an explicit topology/CLI compatibility matrix with evidence, preserve the standalone default, and require proof that the four coordinated/standalone fixture lifecycles use one consistent data model rather than divergent implementations. No feature release claim before owner-approved criteria are observed.
