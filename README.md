# aetherius-harbor-tasks
This repository builds Aetherius Harbor tasks — exam questions for AI coding agents.

Each task is a complete, reproducible bundle:

Instruction — outcome-based prompt (no patch or origin leak)
Environment — pinned, offline-capable snapshot
Oracle — known-good solution that must pass the hidden grader
Verifier — hidden tests and reward, never shown to the agent
Work is organized as a batch of 10 across Unix-tool, TestBench, Broad agentic, and AppCLI families. A task is valid only when the oracle gets full credit, an empty submission scores near zero, and a strong frontier model stays under 50% passed/total.

