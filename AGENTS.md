# Aetherius Coding POC — Agent memory

This project produces **Aetherius Harbor task bundles** (batches of 10) for evaluating coding agents — i.e. **exam questions for AI coding agents**.

## Oracle vs Gemini (never forget)

| Role | Desired result |
|------|----------------|
| **Oracle** (our answer key) | Must pass ~**100%** of verifier tests |
| **Gemini** (difficulty check) | **passed / total tests &lt; 50%** |

They are **not** both supposed to pass. Correctness is a **test pass-rate** (many discrete tests). One test case is not enough for a &lt;50% gate.

Every task: pick repo/PR → Harbor package → prove oracle high / empty low → Gemini difficulty &lt; 50%.

## Always load

1. `.cursor/rules/aetherius-*.mdc` (auto-applied) — includes **QC rubric** (`aetherius-qc-rubric.mdc`)
2. `docs/AETHERIUS_WORKFLOW.md` — full playbook (§1b = every-task mental model)
3. `docs/BATCH_TRACKER.md` — which slot is next
4. `docs/source-extracts/core-qc-rubric.md` — full Core QC Standards checklist

## Source documents (human)

- `[Internal]Aetherius Coding Tasks Quick Guide.docx`
- `Copy of [EXT][TURING] Aetherius Coding Tasks.docx`
- `image.png` (batch of 10 table)
- `Core Quality Control Standards & Rubric.xlsx` (extract: `docs/source-extracts/core-qc-rubric.md`)

Text extracts (for search): `docs/source-extracts/`.

## QC memory (every task)

- Fairness + prompt–verifier alignment + evidence; P0 blocks release.
- RewardKit N/A unless semantic judging is required; never override deterministic reward.
- Validate: oracle ~100%, empty/naive/partial controls, then frontier &lt; 50% correctness; do not book invalid lows.

## Default when user says “start a task”

1. Open next `open` slot in `docs/BATCH_TRACKER.md` (or the slot they name).
2. Follow lifecycle in `docs/AETHERIUS_WORKFLOW.md` §4.
3. Propose candidates → provenance → Harbor scaffold → oracle/verifier → validation → close slot.

## Do not

- Use non-MIT/Apache/BSD sources
- Put goldens/oracles in the agent image
- Skip complexity ≥ 15 or hermetic/no-network requirements
- Guess SHAs, licenses, or coverage numbers
