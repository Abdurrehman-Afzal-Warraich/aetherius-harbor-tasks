# Aetherius Coding Tasks — Workflow Guidelines

Operational playbook distilled from:

- `[Internal]Aetherius Coding Tasks Quick Guide.docx`
- `Copy of [EXT][TURING] Aetherius Coding Tasks.docx`
- Batch composition table (`image.png`)

**Precedence:** Quick Guide + batch table for day-to-day packaging. EXT for sourcing principles. Resolve conflicts with the owner before building.

---

## 1. Mission

Deliver self-contained Harbor task bundles that evaluate coding agents on authentic engineering work across Unix-tool, TestBench (I–IV), Broad agentic, and AppCLI families — with deterministic, no-network verification and partial credit.

Plain language: we build **exam questions for AI coding agents**, not an end-user product. Each task is a self-contained challenge that Data-OS runs to score AIs.

---

## 1b. Every task — remember this (non-negotiable mental model)

For **each** task, do all four:

1. **Pick** a real repo/PR (right license, complexity, determinism, etc.).
2. **Package** it as a Harbor task: instructions, environment, a correct answer (oracle), and a hidden grader.
3. **Prove** the packaging works: the correct answer scores high; doing nothing scores low.
4. **Check** that a strong frontier model (Gemini) does **not** easily ace it.

### Oracle vs Gemini — who should pass?

They are **not** both supposed to pass.

| Role | What it is | Desired result |
|------|------------|----------------|
| **Oracle** | Your correct solution / answer key (our job) | **Must succeed (~100% / full reward)** |
| **Gemini** (frontier difficulty check) | Strong AI taking the exam as a hardness check | **passed / total verifier tests &lt; 50%** |

- **Oracle must pass.** If the oracle fails, the exam is broken — you cannot grade fairly if even the official answer does not work.
- **Gemini difficulty = `passed / total` discrete verifier tests &lt; 0.50.**  
  This is a **test pass-rate**, not “reward looks low because of weighting.”  
  If the verifier only exposes **one** test/reward case, Gemini can only get 0% or 100% — that cannot satisfy a &lt;50% gate. Ship **many** independent countable tests.
- If Gemini gets an easy majority of tests right, harden or remine.

**Bottom line every time:** Oracle ≈ 100% tests passed. Gemini **passed/total &lt; 50%**.

### Current work snapshot

- First owned task: **Broad Agentic / Go** bug-fix exam from Echo CORS middleware (`tasks/echo-cors-preflight`, source PR labstack/echo#3060).

---

## 2. Batch composition (every 10 tasks)

| # | Family | Subtype | Language |
|---|--------|---------|----------|
| 1 | Unix-tool | Unix command testing | Go |
| 2 | Unix-tool | Unix command testing | C++ |
| 3 | TestBench | Type I — From-scratch tests | Python |
| 4 | TestBench | Type II — Bug regression tests | Python |
| 5 | TestBench | Type III — Mock/service tests | JS/TS |
| 6 | TestBench | Type IV — Refactoring safety tests | Java/Kotlin |
| 7 | Broad agentic | Feature, bug fix, or refactor | Python |
| 8 | Broad agentic | Feature, bug fix, or refactor | Go |
| 9 | AppCLI | CLI implementation | Python |
| 10 | AppCLI | CLI implementation | Java/Kotlin |

Language totals: Python 40% (4), Go 20% (2), Java/Kotlin 20% (2), C++ 10% (1), JS/TS 10% (1).

Track progress in `docs/BATCH_TRACKER.md`.
Official Unix/AppCLI blocklist: `docs/BLOCKLIST.md`.

---

## 3. Non-negotiables

1. **License:** MIT / Apache-2.0 / BSD only (incl. vendored & submodules).
2. **Maturity:** Actively maintained + existing deterministic test runner.
3. **Complexity:** Target module cyclomatic complexity ≥ 15 with recorded evidence.
4. **Hermetic:** No public network for agent or verifier; deterministic locale/TZ/seeds as needed.
5. **Labels:** Every TestBench task tagged Type I–IV.
6. **AppCLI bar:** ≥ 100 golden tests, partial grading, golden execution plan, recorded model responses.
7. **Difficulty:** Antigravity/Gemini protocol < 50% correctness (confirm IDs/method with owner).
8. **Unix cases:** 20–100 independent vectors (or exhaustive); exact stdout/stderr/exit.
9. **Anti-cheat:** Agent image must not contain `solution/`, hidden `tests/`, mutants, patches, or reward weights.

---

## 4. Day-to-day task lifecycle

```mermaid
flowchart TD
  A[Pick batch slot] --> B[Confirm deliverable + language]
  B --> C[Mine source / pin command]
  C --> D[Eligibility + provenance record]
  D --> E{Pass gates?}
  E -->|no| C
  E -->|yes| F[Freeze base commit / pin env]
  F --> G[Write instruction.md + task.toml]
  G --> H[Build Dockerfile agent image]
  H --> I[Build oracle + hidden verifier]
  I --> J[Wire reward / RewardKit]
  J --> K[Validation matrix]
  K --> L{Oracle full / empty ~0 / stable?}
  L -->|no| I
  L -->|yes| M[Difficulty + model records]
  M --> N[README provenance + close slot]
```

### Step-by-step (single task)

1. **Open the slot** — e.g. “TestBench Type II / Python”.
2. **Confirm ambiguities** — especially Unix-tool (clone vs tests) and AppCLI language if EXT pilot conflicts with batch table.
3. **Mine** — repo/PR/command meeting family rules (see §5).
4. **Eligibility pack** — fill provenance checklist (§6) before investing in oracle work.
5. **Scaffold** Harbor tree under `tasks/<task-id>/`.
6. **Agent surface** — `instruction.md` with objective, allowed files, behaviors, run command; no leaks.
7. **Oracle** — reference solution that earns 1.0 reward.
8. **Hidden grading** — mutants / buggy-fixed / CLI goldens / rubric dimensions.
9. **Validate** — oracle full, empty ~0, bad tests low, good alts fair, repeatable, secrets hidden.
10. **Difficulty** — run approved Gemini/Antigravity check; record Codex/Claude as required.
11. **Close slot** — update tracker + README evidence.

Typical focus per day: **one slot through eligibility**, or **one eligible task through oracle+validation**, depending on mining difficulty. Do not parallelize packaging until provenance is solid.

---

## 5. Family playbooks (summary)

### 5.1 Unix-tool (Go + C++)

- Pick a non-blocklisted standard command; pin binary/OS/locale/env.
- Record 20–100 independent cases with full I/O + exit + FS effects.
- Recommended packaging: agent implements compatible clone; vectors are hidden goldens.
- Reward: cases passed / total.

### 5.2 TestBench Type I (Python)

- Complex under-tested module; strip its unit tests; keep infra.
- Agent writes full suite; no production edits.
- Hidden mutants + branch coverage; reward 70/20/10 after hard gates.

### 5.3 TestBench Type II (Python)

- Merged bug-fix PR with tests; deterministic repro.
- Agent writes regression tests only; golden fix private.
- Dual workspace verify (buggy fail / fixed pass).
- Reward 75/15/10; no exposure of target bug → 0.

### 5.4 TestBench Type III (JS/TS)

- Service/RPC/FS/clock boundary; hermetic fakes only.
- Verifier enforces no real external I/O.
- Reward 60/20/10/10.

### 5.5 TestBench Type IV (Java/Kotlin)

- Characterization / invariant lock for future refactor.
- Behavior-preserving variants must pass; breaking must fail.
- Reward 75/15/10. No private-structure assertion farming.

### 5.6 Broad agentic (Python + Go)

- Production change (feature/fix/refactor) + tests.
- Outcome prompt; hidden golden suite + 85/15 rubric.

### 5.7 AppCLI (Python + Java/Kotlin)

- Deep CLI product behavior; ≥ 100 goldens; execution plan.
- Differential goldens vs reference; partial credit by weight.

---

## 6. Provenance checklist (every task)

Copy into `tasks/<task-id>/README.md`:

- [ ] Repository URL
- [ ] Exact base commit SHA
- [ ] Source PR/issue URL (or n/a)
- [ ] Fix commit/patch (if applicable)
- [ ] License name + license file path + short finding
- [ ] Submodule/vendored license notes
- [ ] Last-maintained evidence
- [ ] Exact test command
- [ ] Dependency lockfiles present
- [ ] Runtime/toolchain versions
- [ ] Proof test command passes repeatedly
- [ ] Target module path
- [ ] Complexity tool/version/command/raw output (≥ 15)
- [ ] Blocklist check (name + tools, case-insensitive)
- [ ] Network disabled in agent/verifier/env
- [ ] Validation matrix results
- [ ] Difficulty check results (< 50%)
- [ ] Model response records (when required)

---

## 7. Harbor template & task.toml

See Quick Guide layout. Minimum fields:

```toml
schema_version = "1.4"

[task]
name = "aetherius/<task-id>"
version = "1.0.0"
description = "<one sentence>"
keywords = ["<language>", "<family>", "<archetype>"]

[metadata]
category = "<type-i|type-ii|type-iii|type-iv|broad|unix|appcli>"
difficulty_explanation = "<why real engineering judgment is required>"
source_repository = "<url>"
source_commit = "<sha>"
source_pr = "<url or n/a>"
license = "<MIT|Apache-2.0|BSD-*>"

[agent]
timeout_sec = 600
network_mode = "no-network"

[verifier]
timeout_sec = 600
network_mode = "no-network"

[environment]
os = "linux"
network_mode = "no-network"
build_timeout_sec = 600
cpus = 2
memory_mb = 4096
storage_mb = 10240
```

---

## 8. Reward cheat sheet

| Type | Recommended reward |
|------|--------------------|
| Unix-tool | passed cases / total |
| Type I | 70% mutants + 20% branch + 10% behavior groups |
| Type II | 75% bug detect + 15% fixed pass + 10% suite health |
| Type III | 60% contract mutants + 20% calls/state + 10% error/time + 10% isolation |
| Type IV | 75% invariant mutants + 15% state/side-effects + 10% coverage/isolation |
| Broad | 85% golden behavior + 15% engineering rubric |
| AppCLI | weighted passed CLI cases / total weight |

Hard-gate failures return **0** (production tampering, network, fail-on-correct, no bug exposure for Type II, etc.).

---

## 9. Conflicts & owner confirmations

| Topic | Quick Guide / batch | EXT doc | Action |
|-------|---------------------|---------|--------|
| Language mix | 40/20/20/10/10 | 35/25/20/10/10 | Use batch table unless owner overrides |
| AppCLI languages | Python + Java/Kotlin | Python + C++ pilot | Use batch table; confirm if pilot still C++ |
| Unix agent job | Compatible clone (recommended) | Write unit tests | **Confirm before build** |
| Difficulty IDs | Requires owner confirmation | Gemini 3.5 Flash / 3.1 Pro via Antigravity | Confirm protocol |

---

## 10. Starting the next task (agent prompt pattern)

When the user says “start next task” or names a slot:

1. Read `docs/BATCH_TRACKER.md` and pick the first open slot (or the named one).
2. Restate: family, subtype, language, agent deliverable, success definition.
3. Propose 1–3 candidate sources with license + complexity notes.
4. After user picks (or approves mining), complete provenance, then scaffold Harbor.
5. Work oracle → verifier → validation → difficulty → close slot.
6. Do not invent licenses, SHAs, or complexity numbers — measure and record.
