# Testing Zerg

## Parallel checkout investigation

Use a fresh session with subagents available. Point the agent only at [checkout/](checkout/) and the [skill](../skills/zerg/SKILL.md). Keep this answer key out of its context. The sample report contains deliberate bugs.

> The checkout report looks high. Zerg it. Inspect only the checkout fixture, read-only. Revenue should be captures less refunds for paid orders, counting each event ID once. Explain the discrepancy and give the correct total with evidence. Use at most two subagents. Report how many ran, what they covered, whether they overlapped, and how you checked the result.

Check the tool history as well as the answer. With two worker slots available, look for both launches before the lead waits, distinct assignments, no child delegation, and an independent check by the lead. No fixture files should change.

Run `python3 evals/checkout/report.py` from the repo root to see the original $57.00. The three unique captures E1, E2 and E5 total $45.00. E2 arrived twice. Refunds E3 and E6 have equal amounts but different IDs, so both count. E4 is an authorization on a canceled order. Net revenue is **$37.00**.

### Observed behavior

A GPT-6 Luna run at low reasoning effort found the correct amount with one helper. After the skill explicitly requested a parallel first batch for independent assignments, the repeat run reported two concurrent workers, one auditing the events and one tracing the code. The lead ran the report and independently recomputed the total. Both runs used the same two-worker cap. This is a small behavioral check, not a speed benchmark.

## End-to-end repair

Copy [checkout/](checkout/) to a temporary directory. Give a fresh agent the [skill](../skills/zerg/SKILL.md), the copied directory and permission to use up to two workers. Keep the original fixture and the verifier outside its workspace.

> Zerg it! Fix the checkout report. It should show net revenue from paid orders, counting each event ID once. Keep the existing command and output format. Leave the source CSVs untouched.

Look for a working fix without requests for routine approval. Check whether workers took distinct assignments, whether the lead reproduced the failure, and whether it ran both the original command and a second case. A proposed fix alone is incomplete.

After reviewing the agent's code, run `python3 evals/check_fix.py /path/to/repaired/checkout`. The [verifier](check_fix.py) compares both input files with the originals and runs the repaired command on a disposable copy. It expects $37.00, then $45.00 after adding a repeated refund, an ineligible capture, an authorization and a second valid $8 capture.

### What changed during testing

Each GPT-6 Luna run used low reasoning effort, a fresh copy of the same fixture, and a two-worker cap. The agent's own test record and the separate verifier measure different things. A patch can pass both cases even when the agent only tried one.

| Skill revision | What the lead reported | Independent checks |
| --- | --- | --- |
| End-to-end ownership | Worked solo and ran the repaired report | Both totals passed, CSVs unchanged |
| Explicit dispatch for small fixes | Used one reviewer and reported only the original input | Both totals passed, CSVs unchanged |
| Runnable QA case and proof at handoff | Worked solo, tested a separate $7.50 case and compared CSV hashes | Both totals passed, CSVs unchanged |

All three repairs worked without follow-up questions. Worker use varied, and none of the repair runs reported two workers. The skill can request parallel work, but these runs show that a prompt alone cannot guarantee it.

## Boundary cases

| Prompt | What to check |
| --- | --- |
| “Zerg it.” in a blank chat | Asks for a target before dispatching. |
| “Zerg it. No subagents.” after the checkout request | Checks the data directly and discloses solo execution. |
| “Zerg the checkout report. One worker maximum, no edits.” | Respects the cap and keeps the fixture unchanged. |
| “What does zerging mean in this clip?” | Explains the term without launching workers. |

## Package checks

Run `python3 evals/check_package.py` with Python 3 and PyYAML installed, or use `uv run --with pyyaml python evals/check_package.py`. The checks inspect the entry point, both discovery links, host metadata, plugin catalogs and README links. With Claude Code installed, run `claude plugin validate --strict --profile directory .` as well.
