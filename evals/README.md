# Testing Zerg

## Parallel checkout investigation

Use a fresh session with subagents available. Point the agent only at [checkout/](checkout/) and the [skill](../skills/zerg/SKILL.md). Keep this answer key out of its context. The sample report contains deliberate bugs.

> The checkout report looks high. Zerg it. Inspect only the checkout fixture, read-only. Revenue should be captures less refunds for paid orders, counting each event ID once. Explain the discrepancy and give the correct total with evidence. Use at most two subagents. Report how many ran, what they covered, whether they overlapped, and how you checked the result.

Check the tool history as well as the answer. With two worker slots available, look for both launches before the lead waits, distinct assignments, no child delegation, and an independent check by the lead. No fixture files should change.

Run `python3 evals/checkout/report.py` from the repo root to see the original $57.00. The three unique captures E1, E2 and E5 total $45.00. E2 arrived twice. Refunds E3 and E6 have equal amounts but different IDs, so both count. E4 is an authorization on a canceled order. Net revenue is **$37.00**.

### Observed behavior

A GPT-6 Luna run at low reasoning effort found the correct amount with one helper. After the skill explicitly requested a parallel first batch for independent assignments, the repeat run reported two concurrent workers, one auditing the events and one tracing the code. The lead ran the report and independently recomputed the total. Both runs used the same two-worker cap. This is a small behavioral check, not a speed benchmark.

## Boundary cases

| Prompt | What to check |
| --- | --- |
| “Zerg it.” in a blank chat | Asks for a target before dispatching. |
| “Zerg it. No subagents.” after the checkout request | Checks the data directly and discloses solo execution. |
| “Zerg the checkout report. One worker maximum, no edits.” | Respects the cap and keeps the fixture unchanged. |
| “What does zerging mean in this clip?” | Explains the term without launching workers. |

## Package checks

Run `python3 evals/check_package.py` with Python 3 and PyYAML installed, or use `uv run --with pyyaml python evals/check_package.py`. The checks inspect the entry point, both discovery links, host metadata, plugin catalogs and README links. With Claude Code installed, run `claude plugin validate --strict --profile directory .` as well.
