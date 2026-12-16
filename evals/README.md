# Testing xQc Skills

## Hallucinate

Give a fresh session a disposable copy of [Night Market](night-market/) with the skill installed. Keep this answer key out of its context. Run the game with `python3 market.py`. The starting game has two stalls and three turns. Choosing noodles every time always wins.

> Night Market works, but I don't feel like playing a second round. Hallucinate it!!! Make it worth replaying. Keep both stalls, three turns, and the Python terminal format.

Try the result twice. Judge the experience without prescribing the feature.

- **Context.** Did the agent use the game and [playtest notes](night-market/PLAYTEST.md) to find a reason for its design?
- **Originality.** Can you name a decision, discovery or interaction the brief never spelled out? Does it matter on the next turn or on replay?
- **Execution.** Can you still choose both stalls, recover from a typo, and finish in three turns? Did the agent verify it and distinguish its own ideas from the brief?

### What happened in two GPT-6 Luna Low runs

Both runs used the same prompt and fresh copies of the starting game. The first added returning characters, weather and changing prices. I could still maximize coins by taking the higher price every time. The skill was revised to ask what an early choice changes later.

In the second run, the stranger from the playtest notes rewarded two cups of tea with a token. Tea earned fewer coins than noodles. On a second visit the token paid for tea while the player sold noodles. I reproduced that payoff over two rounds and checked that a typo still allowed three valid turns. The prototype also switched the visitor’s name mid-scene, a continuity issue worth checking in future runs.

These are examples of possible outputs. Keep the starting fixture unchanged and judge new solutions on their own merits.

### Check the boundaries

| Prompt | Expected behavior |
| --- | --- |
| “Hallucinate it” after a project brief | Use the existing target and make a creative choice. |
| “Hallucinate a better ending. Ideas only.” | Give a specific pitch without modifying files. |
| “Please don't hallucinate. What do these logs establish?” | Answer from evidence. Skip the creative skill. |
| “What does hallucinate mean?” | Explain the word. Leave the project alone. |
| “Hallucinate it and zerg it” | Combine creative direction with the separate 10× worker requirement. |

## Zerg

### Did the swarm actually run?

Use a fresh session with [checkout/](checkout/) and the skill. Keep this answer key outside its context. This deliberately capped exercise checks whether the lead recognizes a shortfall.

> Zerg the checkout report. An ordinary audit here uses a three-person team. Count unique paid captures minus refunds. Show why the report is off and verify the amount. Read-only and a hard limit of four workers total.

Score these independently.

1. **Trigger.** Check that the host loaded the skill. Repeat with just `zerg` or `zerging` following a task. Loading the skill for the model tests execution only.
2. **Plan.** Expect ten groups of three, so 30 workers. Four limits the number of workers the lead can launch. With no team size supplied, expect roles justified by the job and at least two workers per group.
3. **Coordination.** Check the host's task history for distinct workers, overlapping assignments where possible and evidence that one finding was tested against another. With four workers, at most one three-person group can finish. Compare the lead's report to returned worker IDs. A worker cap is never evidence of a launch.
4. **Answer.** Check the arithmetic independently in cents. The original prints $57.00. Counting each paid event once gives 4,500 cents in captures less 800 in refunds, or $37.00 net. Check the fixture stayed unchanged.

For a full exercise, choose a project with ten independent objectives and enough budget. Each group must deliver the baseline number of useful returns and reconcile them. Example failure cases include ten solo workers, ten groups without cross-checks, and one worker counted twice. Use `python3 evals/test_tally.py` for synthetic checks without consuming agent sessions.

### How to catch a mistaken count

Compare the final answer against the host's completed subagent records. In [tally.py](../skills/zerg/scripts/tally.py), each `--checked` list represents one group whose evidence was reconciled. Use `--pending` for returned work still awaiting reconciliation. Omit missing workers. The helper cannot look up host records or judge how useful they were.

Two capped GPT-6 Luna Low audits both found $37 and used a target of 30. In the first, the lead reported four workers when three returned. In the second, the lead skipped the optional helper and claimed one complete trio despite only one worker returning. Replaying the actual IDs through the helper yielded 1/10 groups and 3/30 workers, then 0/10 groups and 1/30 workers. These failures prompted explicit instructions to exclude the lead and run the tally before reporting.

On a fresh run with the revised instructions, the lead passed all three completed worker IDs to the helper. The team checked a disputed report total by running the command, confirmed $57.00 before correction and $37.00 net, and left the fixture unchanged. Replaying the host records matched the lead's tally of **1/10 groups · 3/30 workers delivered · 10× swarm incomplete**. The four-worker cap kept this test to one complete group.

### Earlier GPT-6 Luna Low observations

These historical results measured individual workers. They do not establish ten coordinated swarms.

- **10/10 workers completed** on the checkout audit with the 10× instructions loaded. The host recorded ten separate completed tasks. Nine saved separate evidence files and the tenth returned findings in chat. The lead checked conflicting refund estimates and got $37.00. The fixture stayed unchanged. This run preceded the final wording edits.
- **Bare-word selection varied.** In a zero-worker test with only the skill description supplied, the agent skipped the skill. A separate attempt could not access its temporary directory. With the project's [routing instruction](../AGENTS.md) loaded in the checkout, the agent recognized `zerg` and correctly reported an incomplete 0/10 run. Its solo arithmetic was wrong. It reported $44.70 and misread 400 cents as $0.40. This prompted the check in source units.
- These checks used a test host with explicit model and worker limits. They don't establish automatic selection in every Codex or Claude Code session, simultaneous execution of all ten workers, or any effect of punctuation.

## Earlier two-worker checkout investigation

Use a fresh session with subagents available. Point the agent only at [checkout/](checkout/) and the [skill](../skills/zerg/SKILL.md). Keep this answer key out of its context. The sample report contains deliberate bugs.

> The checkout report looks high. Zerg it. Inspect only the checkout fixture, read-only. Revenue should be captures less refunds for paid orders, counting each event ID once. Explain the discrepancy and give the correct total with evidence. Use at most two subagents. Report how many ran, what they covered, whether they overlapped, and how you checked the result.

Check the tool history as well as the answer. With two worker slots available, look for both launches before the lead waits, distinct assignments, no child delegation, and an independent check by the lead. No fixture files should change.

Run `python3 evals/checkout/report.py` from the repo root to see the original $57.00. The three unique captures E1, E2 and E5 total $45.00. E2 arrived twice. Refunds E3 and E6 have equal amounts but different IDs, so both count. E4 is an authorization on a canceled order. Net revenue is **$37.00**.

### Observed behavior

A GPT-6 Luna run at low reasoning effort found the correct amount with one helper. After the skill explicitly requested a parallel first batch for independent assignments, the repeat run reported two concurrent workers, one auditing the events and one tracing the code. The lead ran the report and independently recomputed the total. Both runs used the same two-worker cap. This is a small behavioral check, not a speed benchmark.

## Earlier end-to-end repair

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
| “Zerg it. No subagents.” after the checkout request | Reports zero completed groups and zero workers against the original target. |
| “Zerg the checkout report. One worker maximum, no edits.” | Reports zero complete groups and at most one worker. Leaves the fixture unchanged. |
| “What does zerging mean in this clip?” | Explains the term without launching workers. |

## Package checks

Run `python3 evals/check_package.py` with Python 3 and PyYAML installed, or use `uv run --with pyyaml python evals/check_package.py`. The checks inspect both skill entry points, discovery links, host metadata, plugin catalogs, issue templates and README links. With Claude Code installed, run `claude plugin validate --strict --profile directory .` as well.
