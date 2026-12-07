# Federated Agentic SDLC — design and implementation handoff

**Date:** 2026-12-07  
**Status:** PROPOSED — owner review required; no implementation or release authorized by this document.  
**Reviewed baseline:** `main` at `cd77db43c77d3aebaed3529d0b63a81d2d0dc8cf`, kit 0.45.0. Reconcile against the actual checkout before work.  
**Audience:** kit maintainer / Claude Code or Copilot CLI session working on the kit itself.  
**Companion:** [FEDERATED_SDLC_TRIAL.md](FEDERATED_SDLC_TRIAL.md) — proposed pre-registration, acceptance and negative cases.

## 1. Intent and scope

The owner's architectural direction is application-level coordination, driving SDLC adoption into UI and backend projects and coordinating delivery of business features. **Owner scope extension, 2026-12-07: support four models — standalone, coordinated monorepo, coordinated multi-repo and hybrid.** The unit of coordination is a component (project), not a repository. A repository is a Git/PR boundary; a component is a work and verification boundary. The coordinator can be a dedicated repository or the root of an application repository. Preserve each repository's ownership, engineering rigor and ability to operate independently. A business feature is an application-level unit; the existing arc/branch/PR invariant remains per Git repository. **§11 is the topology-neutral amendment and takes precedence wherever earlier sections equate component, work package and repository.** The earlier multi-repo examples remain valid instances of the generalized model. The design is optional, GitHub-focused, and language-agnostic.

This is an input to the existing feature-plan process, not a ratified phase spec, replacement SDLC, field report, or approved amendment to the standing decisions. The specific names, schemas, batch order and acceptance thresholds below are proposed. Do not install the kit into the kit's own repository. Do not start implementing until the owner rules on the questions in §9.

## 2. Review against the existing kit: corrections to the initial brainstorm

| Current evidence | Implication for federation |
|---|---|
| [SDLC.template.md, Shape and Owner halt points](sdlc-kit/templates/SDLC.template.md) explicitly requires one arc/branch/PR, strictly sequential slices, read-only fan-out, owner-typed command boundaries. | Preserve the entire local lifecycle. Add application phase and work package ABOVE the local phase, not multi-repo slices or automatic chaining. A coordinator is initially a human-guided planning and reconciliation session, not an autonomous executor. |
| [FEATURE_PLAN_HISTORY.md](FEATURE_PLAN_HISTORY.md) §1, §4, §5, §14: F3 runner rejected after trial; no measured value, recovery and blocked paths unexercised, evidence degraded across boundary. | No persistent parent session, auto-implementation dispatch, autonomous close-out or parallel writes in MVP. A later trial must prove both value and safety before explicitly reopening these rulings. |
| [next-slice.md](sdlc-kit/commands/next-slice.md) permits an OWNER-DECIDED scope skip, but re-derivation can reopen it. [end-slice.md](sdlc-kit/commands/end-slice.md) is owner-typed only. | Carry approved scope and provenance; it is not blanket authorization. Local owner accepts commission and invokes commands; a changed spec, evidence, constraint or assumption reopens the relevant decision. Coordinator cannot impersonate the owner. |
| [end-phase.md](sdlc-kit/commands/end-phase.md): acceptance, whole-arc review, merge approval, actual verification and CI evidence. | Local acceptance/merge and application acceptance/release are separate evidence. No local approval waived just because app tests pass. Pre-merge composed testing should use exact candidate refs; revalidate actual merged versions before declaring delivery. |
| [sdlc-state.template.py](sdlc-kit/templates/sdlc-state.template.py) state is per clone/worktree, not committed; hooks are cooperative controls. | Do not share local .git state or remotely toggle guards. Application execution ledger is durable and separately owned. CI and protected branches are actual enforcement boundaries. |
| [PROJECT_INDEX.template.md](sdlc-kit/templates/PROJECT_INDEX.template.md) bounded current view and history; [FIELD_REPORT_2026-12-02.md](FIELD_REPORT_2026-12-02.md) records written with no reader. | One authoritative home per fact; derived status must have a reader and a failure path; no transcript-only evidence. Bounded orientation at both levels. |
| [FEATURE_PLAN.md](FEATURE_PLAN.md) standing decisions and §107–108: cite-or-say plan-check; execution changes trial-first; rule audit after two eligible field arcs. | Map application decisions/behaviors to packages and integrated tests; local plan-check remains intact. Pre-register value and negative cases; no confirmed catch after two eligible field arcs is a deletion candidate, not an automatic deletion. |
| [KIT_INVARIANTS.md](KIT_INVARIANTS.md), [sdlc-setup.md](sdlc-kit/commands/sdlc-setup.md), [sdlc-update.md](sdlc-kit/commands/sdlc-update.md). | Canonical template wins, project-owned files never silently overwritten, CLI-specific install mapping, measurable proofs, environment-specific claims, version/manifests. Root-only planning material stays outside the shippable bundle. |

The important change from the initial conversation is that the coordination repository does **not** automatically run implementation agents in other repositories on day one. The human follows the existing local commands. Federation of governance is valuable even without federation of execution.

## 3. Architecture

```mermaid
flowchart TD
  O[Application owner / delegated reviewers] --> C[Application coordination repo]
  C --> P[Approved phase and dependency plan]
  P --> U[UI repo: local phase and slices]
  P --> A[Service A repo: local phase and slices]
  P --> B[Service B repo: local phase and slices]
  U --> V[Candidate manifest and integration verification]
  A --> V
  B --> V
  V --> R[Application acceptance and release decision]
  R --> M[Local approved merges and staged deployment]
  M --> Q[Verify actual merged or deployed versions]
```

### 3.1 Operating roles, distinct from adoption modes

- **Standalone (default):** exactly today's New/Existing setup and lifecycle. No mandatory federation artifacts, dependencies, new questions or behavior changes.
- **Coordinator:** application-level planning, topology, cross-service contract coordination, work package commissioning, integration tests, evidence reconciliation and release readiness. Has its own locally governed source changes (integration tests/tools/docs). A docs-only coordinator must have a meaningful validation gate, not fake lint/typecheck commands that always pass.
- **Participant:** ordinary repo kit with optional membership metadata and commissioned local phases. Local fixes and upgrades can proceed independently; changes affecting shared contracts or app-wide invariants must surface to the coordinator(s).

These are roles, not exclusive technology classifications. A service may participate in several apps; do not assume one coordinator has exclusive ownership. MVP: one coordinator per trial application, a single active local arc per repository, no automatic multi-coordinator resolution. Reject conflicting commissions, report ownership and ask the humans to resolve. No nested coordinators in MVP.

### 3.2 Authority and data model

| Fact | Authoritative home | Who reads it / when |
|---|---|---|
| Membership, approved application topology | Coordinator registry | Adoption, plan, status and phase close |
| Application behavior and cross-service trust boundaries | Coordinator product contract and ratified phase spec | Planning, package creation, application review |
| Interface definition | Explicit named contract owner/path + version or digest | Providers/consumers and integration checks |
| Local code, runtime conventions, gate baseline, kit version | Participant's existing records and actual checkout | Adoption check, local commands, status reconciliation |
| Local scope, slice status, RED/review/mutation/verify evidence | Local phase spec/index/commits and CI | Local close and coordinator evidence collector |
| Package assignment and dependencies | Coordinator execution plan, versioned | Commissioning, readiness and phase close |
| Actual PR status and head/merge SHA | GitHub | Each reconcile and before transition |
| Candidate composition and integrated verification | Coordinator manifest and test evidence | Application acceptance, merge/release readiness |
| Production artifact versions/deployment outcome | Deployment system evidence, linked from coordinator | Post-merge verification and release close |

Avoid two editable copies of status or contracts. A coordinator can reference canonical OpenAPI/event schemas in provider repos or own a shared contract artifact if the owner explicitly chooses it. Copies are generated and pinned, not independently edited. Human-friendly application index is a bounded view of the underlying records, not a second ledger. The local index remains authoritative locally. Durable record means committed on the appropriate controlled branch or in immutable, retrievable CI artifacts, not a temporary checkout or chat summary.

### 3.3 Proposed layout (logical, not required implementation)

```
application-coordinator/
  CLAUDE.md                     # installed entry
  spec/
    SDLC.md                     # canonical coordinator process, role recorded
    PROJECT_INDEX.md            # bounded app orientation / references
    PRODUCT_CONTRACT.md
    BACKLOG.md
    ARCHITECTURE.md             # trust and dependency boundaries
    federation/
      repositories.json         # registered repositories, scope, owners
      phases/APP-012/
        PHASE_SPEC.md           # ratified application decisions + behaviors
        PLAN.json              # package IDs, revisions, dependencies
        decisions.md
        evidence/              # append-only records or verified pointers
        candidate.json         # complete testable composition
        release.json           # actual releases / transitions, if applicable
  integration-tests/
  environments/
  tools/
  .github/workflows/
```

Participant: existing paths unchanged, plus proposed `spec/federation/` membership and immutable commission pointer (or equivalent records in existing spec). Prefer JSON for machine records initially (Python stdlib, no YAML parser dependency); human specs remain Markdown. Owner to rule exact path/schema. No nested Git clone committed to coordinator. Workspace mapping lives outside tracked repo or in ignored local config; each command validates repository identity and root before writes.

### 3.4 Illustrative registry (not production schema)

```json
{
  "schema_version": 1,
  "application_id": "reports",
  "repositories": [
    {"id":"ui","remote":"company/reports-ui","default_branch":"main","role":"ui","owner":"ui-team","depends_on":["reporting","entitlements"]},
    {"id":"reporting","remote":"company/reporting-service","default_branch":"main","role":"service","owner":"reporting-team","depends_on":["entitlements"]},
    {"id":"entitlements","remote":"company/entitlements-service","default_branch":"main","role":"service","owner":"identity-team","depends_on":[]}
  ]
}
```

Stable IDs are not filesystem paths. Validate uniqueness, known membership, remote identity, canonical ownership, schema version and access. Runtime topology can have cycles; execution prerequisite DAG cannot. Model dynamic discovery, environment and external dependencies explicitly rather than fabricating completeness. Status/version observed from local adoption records/remote commits is not a registry assertion.

## 4. Lifecycle

### 4.1 Adoption: coordinator drives, participant owns

1. Initialize coordinator role with meaningful baseline/gate and owner approval, using a small pilot application. Explicitly register candidate repositories and read permissions. Discovery is read-only; report unknown/denied repositories.
2. Inspect default branch, existing kit version/role, project-owned files, actual gate/CI, dirty worktree, dependencies and ownership. Produce adoption/update/no-change/blocked proposals, one per participant.
3. On owner-approved proposal and explicit local authority, enter the participant's repo in a separate root session and run existing setup/update as appropriate. Preserve project-owned files, merge rather than overwrite; no bulk rewrite. Record baseline honestly; a red existing baseline enters stabilization per current rules. A red baseline is not an app-wide quality exemption.
4. Verify install wiring, hooks, CLI-specific probes and local gate; use normal adoption PR and human approvals. A participant is registered as ready only after the relevant adoption is merged and evidence read. Unadopted/read-only third-party dependencies may be tracked as external; never represented as managed/verified participants.
5. Reconcile versions, divergence and deliberate declines; version compatibility is checked, not assumed. Coordinator and participant upgrades are proposals using the existing update process, not forced lockstep.

A second adoption attempt is idempotent: no duplicate PRs or registrations, no silent resets. Registration alone confers neither write permission nor approval.

### 4.2 Application planning and commissioning

Run an application-level plan in the main owner-facing coordinator session. Reuse current requirements interrogation, adversarial sweeps, consequence and preserved-contract reviews. Survey every registered/touched repo read-only at pinned refs; missing access is a blocking unknown if relevant. Ask owner about affected boundaries, user journey, non-goals, authorization, data ownership, failures/retries/idempotency, compatibility, migration/recovery, logging and operational consequences. The approved plan maps every application Decision/Behavior ID (or explicit part) to local package(s), integration criteria, or an explicitly approved non-build disposition. Extend plan-check or provide an equivalent reader for this separate shape; do not weaken local plan-check.

Create a work package = commission for a repository-local phase, NOT a new cross-repo slice. Include unique app/phase/package IDs; repository identity; baseline SHA; immutable parent spec revision/digest and decision IDs; approved scope/non-goals; local constraints; contract version/pointer; deliverables/exit criteria; prerequisite types; owner route; risk and acceptance evidence expectations. Participant re-derives against current code and owner-approved local spec before implementation. Any mismatch returns a structured decision request; no silent reinterpretation or scope skip.

Dependency types: contract-approved, implementation-verified, integration-verified, merged, deployed. Do not equate contract availability to provider readiness. Validate IDs and prerequisite graph; pick only ready work packages. Initial dispatch is a handoff to the human: the local /plan-phase -> /next-slice -> /end-slice -> /end-phase lifecycle is unchanged, including fresh sessions. Hold the global phase open until its app evidence is complete.

Example feature: report subscriptions. Approve API/event contracts and entitlement policy; commission reporting, entitlements, notifications and UI packages; frontend may implement against approved contract fixtures, but actual provider/consumer verification is still required. The integration test exercises subscribe -> report published -> authorized notification, and denial/revocation/retry paths. This is illustrative, not a description of an existing adopter.

### 4.3 Decisions and approval routing

Application owner approves feature, decomposition, shared design and application acceptance; local owner(s) approve repository scope/design/acceptance/PR merge under existing rules; release owner approves deployment if in scope. One human may occupy multiple roles, but decisions must be individually scoped and evidenced. No agent-as-owner. Record actor, role, decision ID, scope, exact spec/candidate revision, time and evidence reference. Silence, stale decisions, unverified status or an agent's summary are not approval. A signed/identity-backed GitHub review can be the source when policy says so; a JSON string naming an owner is not authentication.

No sixth mandatory halt proposed for local standalone; app-level decisions are meaningful additional decisions, not duplicated trivia. Use the existing OWNER-DECIDED skip only where an actual local-authorized decision covers the current slice and passes re-derivation. Acceptance personally exercised or explicitly delegated and labeled per existing rule; the application acceptance is not local acceptance by proxy. Owner-typed command boundaries remain. If any future background agent reaches a design issue, persist it and stop for main-session resolution; test before allowing this execution model.

### 4.4 Evidence and state transitions

Proposed work package progression: proposed -> approved -> commissioned -> in-progress -> local-ready -> integrated -> merge-approved -> merged -> delivered; blocked/stale/failed/abandoned are explicit outcomes, not silent success. For early pilot, keep fewer states if possible; derive GitHub states instead of maintaining them independently. Coordinator status must distinguish not observed from failed and from observed pass. An app phase can be complete/accepted without production release only if explicitly labeled with the actual scope; never label merge as deployed.

Evidence entry minimum: schema version, package and repo ID, parent plan digest, base and candidate commit SHA, gate command/environment/result and report URI, local close-out evidence refs, PR number/head, named CI checks/run IDs and conclusions, contract digests, uncovered dependencies, timestamp, and separately sourced approval refs. Include actual logs or immutable pointers; not prose verdict only. CI checks must be the expected checks for the expected SHA, not any green workflow. Missing or inaccessible data -> unknown/blocked, fail closed for readiness. Avoid secret or customer data in evidence.

A candidate composition pins **every** participating runtime repository (including unchanged dependencies), contract digests, build/artifact digests when available, fixture/environment revision and configuration fingerprint (non-secret), and integration suite revision. If a relevant head/base/contract/artifact/environment changes, invalidate dependent verification and acceptance; recompute affected DAG; re-run and reapprove where scope changed. Reconcile using current remote state, never cached green alone.

Persist transitions and operation IDs; compare expected revision before updating the ledger. Repeated reconciliation is idempotent. Initial single writer (human-facing coordinator) prevents lost updates. Do not store volatile in-progress state as though already merged; use a controlled phase branch and deterministic recovery. After interruption, re-read repo/PR/CI facts before any action. If an operation's outcome is ambiguous, inspect before retry. No default deletion of user worktrees or branches.

### 4.5 Integration and delivery

Quality layers: repository gate (unchanged), interface compatibility tests (provider and consumer), assembled application gate (real composition, user-visible and failure paths), then release readiness (if scope requires). Reuse existing change-verify and whole-arc review, extend coverage to cross-service concerns; no green unit suite can waive an unverified integration. Test doubles are not proof of provider interoperability. Integration failures reopen the responsible package(s); do not patch participant sources from coordinator root.

Coordinate candidate verification while local PRs are open/ready and prior to app-level merge plan approval. Local /end-phase ordering must be preserved: in pilot owner stops at merge approval as needed while composition is tested. If local commands cannot pause/resume reliably, trial the manual workflow and explicitly record the gap; do not silently modify local rules. A draft PR for CI follows the current exception; coordinator cannot open a normal local PR ahead of /end-phase.

Multi-repo merge is NOT atomic. Approve ordering, compatible intermediate versions, rollout switches, migration expand/contract, rollback/forward-fix criteria and actual recovery owner. Permit backward-compatible preparatory changes to merge only under the approved plan and local approvals. If one merge fails, record partial state, halt remaining unsafe operations, reconcile real heads, choose recovery with owner. Rebuild or resolve actual post-merge SHAs/artifacts (squash/rebase can change identity), verify the real composition before declaring app delivery. Production deployment is a separate scope and approval; no live mutations in the MVP. Where CI/environment unavailable, declare unverified and do not claim release-ready.

## 5. Command surface (proposed)

Favor incremental additions over overloading daily loop semantics. Names and exact syntax are for owner ruling.

| Entry point | Initial behavior |
|---|---|
| /sdlc-setup | Add explicit federation role opt-in, separate from New/Existing; preserve standalone default. |
| /sdlc-adopt (candidate) | Read-only inventory and adoption plan, human-mediated invocation of local existing commands; verify merged adoption. |
| /plan-phase (coordinator role) or separate /plan-application-phase | Owner interview, read-only repo surveys, application spec and package plan. |
| /next-work-package (candidate) | Compute ready/blocked set and export one scoped commission for human dispatch. Does not launch an implementation agent or call local /next-slice. |
| /sdlc status or /sdlc-status (candidate) | Reconcile observed evidence and report provenance, stale/unknowns, next owner decision. No remote mutation on status. |
| /end-phase (coordinator role) or separate /end-application-phase | Application gate, app acceptance, approved merge/release plan and final reconciliation; no auto-merge in pilot. |
| /sdlc-retro / /sdlc-update | Aggregate linked local retros and propose coordinated upgrades; preserve per-project choices and local evidence. |

Do not repurpose /next-slice or /end-slice to silently dispatch or collect unrelated work packages. Their local TDD lifecycle stays meaningful in every repo, including coordinator tooling/tests. Prefer a small deterministic helper for validation/reconciliation and thin prompts; no new custom agent unless value proven. CLI-specific wiring must be measured, not assumed. No provider-specific cloud job scheduler in initial scope.

## 6. Security and enterprise constraints

Treat registry paths, repository content, issue text, test logs, agent output and remote metadata as untrusted inputs. Validate canonical repo identity and resolved root (no traversal, symlink escape or arbitrary shell fragments). Use allowlisted commands, argument vectors and narrowly scoped credentials. Separate inventory read from participant write/PR/deploy permissions; no blanket PAT, no credentials in records, no agent access to production by default. Respect branch protection/CODEOWNERS and CI controls; do not call local cooperative hooks security boundaries. Capture denied access as a blocker, not a reason to bypass. For a broker-dealer-like deployment use synthetic data, controlled integration infrastructure, separation of duties and audit retention; this proposal does not certify regulatory compliance.

## 7. Implementation seams

Re-derive actual ripple inventory at implementation; the following is a starting list, NOT exhaustive (history §4a).
- Canonical process: SDLC.template.md, CLAUDE.template.md, PROJECT_INDEX.template.md, PRODUCT_CONTRACT and setup records; add dedicated federation templates only as needed.
- Commands: sdlc-setup, plan-phase, next-slice (approval provenance only if warranted), end-slice (owner boundary), end-phase (local integration handoff), sdlc, retro, update; don't change local command semantics casually.
- Checks: existing close-out plan-check and proof suite; add schema/topology/DAG/evidence validators with specific negative cases and mutation proof if/when shipped. No new hook until its environment probe/trial/offer/ramp is approved.
- Distribution: canonical setup install mapping, both READMEs, COPILOT and SKILLS reference, update classifications and transition notes, CLAUDE.md docs, invariant ledger, kit-check, release manifest and changelog only when shipping. Reconcile from git-tracked files and existing names; no hand-maintained ripple census.
- Repo root: proposal material only. Do not ship it under sdlc-kit/. After owner rules, integrate a pointer/decision record into FEATURE_PLAN.md with next free section number (do not preassign one) and update root inventories as required. Avoid duplicating the spec.

## 8. Incremental implementation sequence

| Batch | Deliverable and stop condition |
|---|---|
| F0 — decision and trial design | Owner rules on §9 and trial criteria, inspect latest plan and runtime capabilities, select fixture/pilot. No shipped kit change. |
| F1 — manual federation spike | Outside shipped bundle, set up one coordinator + existing standalone kit in UI and two services, manually onboard and record registry/commission/evidence. Exercise one meaningful cross-repo feature sequentially. Report friction and actual value; no automatic adoption. |
| F2 — minimum adoption + planning | Only after owner reads F1: opt-in roles, registry validation, repeatable adoption proposal, application spec and package mapping, deterministic readiness. Both CLIs and standalone regression, setup/update paths; no write fan-out. |
| F3 — evidence + integrated acceptance | Implement manifest, status reconciliation, immutable evidence refs, stale invalidation and candidate composition test; prove missing checks and broken contracts fail. Manual merge sequencing; post-merge reconcile. |
| F4 — controlled field rollout | Run at least the owner-approved pilot; compare to manual baseline, file retro, apply two-eligible-arc rule audit and release readiness. No feature tag until existing release check passes and owner approves. |
| F5 — optional automation research | Separate pre-registered trials for dispatch, parallel independent repository implementation and remote execution. Explicitly revisit historical rejection only with owner approval; prove halt routing, recovery, unchanged evidence, no bypass and material value. May be rejected indefinitely. |
| F6 — optional deployment orchestration | Separate proposal for credentials, release evidence, staged migrations and recovery; no production writes under prior batches. |

Batch labels here are illustrative federation work IDs, not kit's historical F1/F3 designations. Split each into fresh-session-sized work in canonical feature plan. Standalone regressions or missing human authorization stop rollout. See companion trial for more precise criteria.

## 9. Owner rulings owed before implementation

1. **Role and naming.** Recommend coordinator + participant as optional roles; standalone default; New/Existing remain separate. Is membership multi-application from day one or explicitly limited in pilot?
2. **Execution boundary.** Recommend manual dispatch and sequential execution initially, no changes to owner-typed /end-slice or read-only subagent policy. Is this acceptable as the first proof of value?
3. **Command design.** Prefer distinct app planning/close and work-package commands where role routing risks confusing existing semantics; reuse setup/update/status as appropriate. Choose minimal surface after F1.
4. **Contract authority.** Recommend one explicit canonical owner/location per API/event; app coordinator references pinned contracts and owns app-wide behavior. When should shared contracts be hosted centrally?
5. **Approval model.** Recommend independent local approvals plus scoped app acceptance and merge-plan approval, with documented delegation. Identify actual human roles and accepted approval evidence.
6. **Records and runtime.** Recommend small JSON machine records, Markdown human specs, GitHub+Git-backed durable evidence, Python stdlib checker if needed; no new runtime dependencies for standalone. Confirm.
7. **Initial boundary.** Recommend manual merge coordination and post-merge composition verification; automated deployments, nested coordinators, multi-active-local-arcs, and distributed worker runtime out of MVP.
8. **Pilot and value criterion.** Approve fixture vs real adopter, baseline comparison, measures and thresholds in companion; no invented pass criteria after trial.
9. **Release strategy.** Recommend non-shipped spike, owner review, opt-in additive release only on evidence; no version or changelog change for this handoff. Choose version only after scope and checks are known.

## 10. Start here — instructions for the receiving maintainer session

Read root CLAUDE.md, KIT_INVARIANTS.md, FEATURE_PLAN.md standing decisions/active work and historical §1/§4/§5/§14/§16. Read this including §11 and the companion including §8. Verify current branch, baseline and release state; search for an existing federation effort before creating a new plan. Present owner an executive summary with numbered rulings above, recommended choices and conflicts with standing rules. Do not treat this proposal as OWNER-DECIDED. Record only actual answers in canonical plan; turn unanswered items into blockers. Pre-register trial on owner approval; then execute one fresh-session batch at a time. Before release run /kit-check, all affected proof suites and current required release proof suite; verify install mappings, manifests and upgrade behavior. Do not tag, merge, deploy or change participant repos merely because this handoff exists.

**Handoff limitations:** documentation and selected implementation paths reviewed remotely; no kit code executed, no local/CI/CLI environment probes or multi-repo/monorepo trial performed. This is an architecture proposal grounded in current repo rules, not verified support for federation.


---

## 11. Four supported application models — topology-neutral amendment

The owner requested monorepo support in addition to the original multi-repo design, and explicitly requested the existing single-app/repo model be included. Support these four topologies through one component model, not four separate implementations. Mechanisms below are proposed, pending the existing owner-ruling process.

| Model | Git topology | Coordinator | SDLC installation | Arc / PR boundary |
|---|---|---|---|---|
| Standalone | One repo, one project | None required | Existing root install, unchanged | One local arc, one branch, one PR |
| Coordinated monorepo | One repo, multiple component paths | Repository root | One root install; component-specific records/gates | One repository arc/PR grouping component work packages |
| Coordinated multi-repo | Multiple repos, typically one component per repo | Dedicated coordination repo (or registered root if appropriate) | Root installation per managed repo | One arc/PR per participating Git repository |
| Coordinated hybrid | Multiple repos, at least one with multiple component paths | Dedicated repo or application monorepo root | Root installation per managed repo; scoped component profiles | One arc/PR per Git repository, potentially multiple packages per arc |

Standalone is the default and requires no new fields, runtime dependencies or enrollment. Operating roles (standalone, coordinator, participant), adoption modes (new, existing), and topology are distinct axes. A coordinator root may itself contain components. A participant repository may contain several components. One repository can have several packages in an application phase but cannot acquire several simultaneous arcs under the current kit rules. No new parallel implementation is authorized.

### 11.1 Model and shared registry

Application phase -> component work packages -> sequential slices/TDD. A repository arc groups the packages sharing a Git boundary. Packages are scoped to a component by default; an explicitly approved shared-path/cross-component slice may be warranted for a coherent behavior. Preserve existing local owner-typed commands, fresh context, close-out and whole-arc review. A shared library, schema, migration directory or infrastructure folder is either a registered component or an explicitly owned shared path with a declared impact policy.

Proposed logical registry replaces the repo-only shape in §3.4:

```json
{
  "schema_version": 1,
  "application_id": "reports",
  "coordinator": {"repository_id":"app","path":"."},
  "repositories": [
    {"id":"app","remote":"company/reports","default_branch":"main"},
    {"id":"worker-repo","remote":"company/worker","default_branch":"main"}
  ],
  "components": [
    {"id":"ui","repository_id":"app","path":"apps/ui","owner":"ui-team","depends_on":["api"]},
    {"id":"api","repository_id":"app","path":"services/api","owner":"api-team","depends_on":["contracts","worker"]},
    {"id":"contracts","repository_id":"app","path":"packages/contracts","owner":"api-team","depends_on":[]},
    {"id":"worker","repository_id":"worker-repo","path":".","owner":"worker-team","depends_on":["contracts"]}
  ]
}
```

This illustrates hybrid. Pure monorepo moves worker into services/worker in app. Pure multi-repo maps each component to its own repository and ".". Standalone conceptually maps one component to "." without materializing a registry. Component-specific gate, baseline, source/test ownership, shared paths, contract pointers and runtime dependencies live in authoritative component records. Repository identity and normalized Git-relative path are separate from logical component ID. Reject unknown references, duplicate IDs, ambiguous ownership/overlap unless explicitly modeled, path traversal/symlink escape, case collisions on supported Windows environments and mismatched Git roots/remotes. Nested Git repos/submodules must not be mistaken for parent folders; explicit separate registration or exclusion, advanced submodule handling deferred. Runtime dependency cycles can be legitimate; execution prerequisite cycles cannot.

### 11.2 Root installation and adoption

Adopt per Git repository, enroll per component. In a monorepo the coordinator runs setup once at Git root; inventory existing project/workspace/build configuration, nested instructions, CI, owner boundaries and existing gates. Propose component enrollment and baseline/gate recipes, preserve local docs and get approval. Never create nested .git directories or mechanically install a complete standalone kit in each component folder. Existing component docs stay authoritative where designated. Discover dependency graph from real artifacts or record unknowns; no fabricated completeness. Adopt new components idempotently without reinstalling unrelated projects. Reuse the same registry/enrollment process in multi-repo and hybrid; remote adoption uses the original setup/update workflow in each Git root.

Illustrative monorepo layout:

```text
application/
  .git/
  CLAUDE.md
  .claude/                      # canonical root install
  .github/                      # root hook routing / CI, Copilot install
  spec/
    SDLC.md                     # canonical repository process
    PROJECT_INDEX.md            # repository arc and app orientation
    PRODUCT_CONTRACT.md         # app behavior
    federation/
      topology.json
      components/ui/            # scoped records and pointers
      components/api/
      phases/APP-012/           # app spec, package plan and evidence
  apps/ui/
  services/api/
  services/worker/
  packages/contracts/
  integration-tests/
```

No independent local phase index competing with repository PROJECT_INDEX. Use component records and bounded views, load on demand. Coordinator tooling itself retains a meaningful gate. Existing paths need not be reorganized. Exact names/schema remain for owner ruling.

### 11.3 Git lifecycle, hook routing and isolation — implementation hazards

The current 0.45.0 helpers are Git-root-oriented: sdlc-state.template.py resolves .git and stores per-worktree state; gate launchers and guard dialects inspect the root, use configured source/test patterns, and close-out.template.sh reads root spec paths at a commit. Simply copying the kit into subfolders or changing cwd risks misrouting tests, evidence and state.

- One root command/hook install per repository; opt-in component-aware router selects approved active component and impacted component gates using canonical Git-relative changed paths, including shared files, rename/delete old paths and multi-file edits. Run commands with explicit cwd and validated argument vectors. Unknown/unowned scope fails readiness; hooks retain current error-direction doctrine and visibly report uncovered edits, never silently report green.
- Root SDLC state stays per worktree; component/package ID is explicit scope metadata. Do not shard it into independently mutable component arc states. Isolate RED evidence by component/test recipe and slice; a failing UI test cannot license API production edits. Shared-path scope must name affected components and required evidence. Prove both CLI hook dialects and Windows/WSL path handling on actual measured payloads before shipping. Keep current standalone hook behavior.
- Local close-out checks component gate, tests, review, mutation and verification; repository whole-arc review covers all committed component work and shared files. Root gate/CI checks affected components plus reverse dependencies per approved impact rules; uncertain impact triggers full appropriate gate or a blocker, never omission. Baselines and coverage floors are per declared gate; one green component does not cancel another red one.
- A pure monorepo application phase uses one branch and one PR for its component work, including integration evidence scoped to the candidate; no fake independent component PRs. Component owners review their paths via actual approval policy; shared application acceptance does not erase required local approval. Multi-repo and hybrid group packages by Git boundary and use ordered compatible merges only between repos, as §4.5. One Git merge does not make multiple runtime deployments atomic.
- Evidence binds component ID/path, package/spec revision, full repository candidate SHA and relevant gate/test artifacts. Candidate manifest pins each Git repository once, mapping components to that revision, plus artifact/contract/environment and suite digests. A candidate SHA change invalidates app acceptance; any scoped reuse of local evidence requires an explicit proven impact rule. Reconcile actual merge SHAs and deployment artifacts; never equate a shared SHA with integration success.
- Component dependencies determine planning and tests; repository identity determines locks, branches, state, PRs and merge order. Future automation must serialize same-repo work unless an explicit later owner ruling and evidence establish a different safe model; parallel cross-repo execution remains deferred under the original ruling.

### 11.4 Roadmap and owner decisions amendment

F0: approve component identity, ownership, shared-path and gate-selection rules, root install and four-model scope; choose pilot order and compatibility matrix. F1: manually prove both pure monorepo and pure multi-repo with equivalent UI + API + worker components; standalone control and a hybrid smoke/negative fixture. F2: one registry and adoption model with repository and component resolution; prove root-level setup/update in both CLIs and no standalone changes. F3: component-aware gate/RED/close-out and shared-path impact evidence; candidate composition, integration and Git-boundary-aware reconciliation. F4: field validation and explicit supported topology/CLI matrix; do not market unproven models as supported. F5–F6 remain optional separate trials. Each batch sized for fresh sessions in canonical plan; no change to historical ruling on parallelism.

Additional owner rulings: (10) approve root install and repository arc grouping vs independent folder installations (recommend root); (11) approve component identity/schema, explicit shared path ownership and conservative impact selection; (12) approve order and release gate for all four topology variants. See companion §8 for test criteria. Any departure from existing repository-level lifecycle needs a new explicit ruling and trial. The requested four models are scope, not authorization to implement these mechanisms without review.
