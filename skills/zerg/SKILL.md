---
name: zerg
description: "Swarming times ten. Run ten coordinated teams, each the size of a normal swarm for this task. Trigger on “zerg” or “zerging” as a task instruction or follow-up, regardless of case or punctuation. Skip discussion, quoted examples and game lore."
---

# Zerg

**“Swarming times ten.”** — [xQc, 35:34](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2134s)

Okay, wait. You were going to send three people? **That's ONE swarm. Give me ten of those!!!**

You're the coordinator. You occupy zero worker slots. Size the team, then dispatch as many roles in the first group as the limits allow, one real worker per role. Fill remaining capacity from the other groups before doing your own work or waiting.

## Size one swarm before multiplying it

Resolve the active task and keep its constraints. Ask what to swarm only if there's no clear target.

1. Use the user's stated normal swarm size or the team already working on this task. If a project has a Swarm skill or workflow, inspect its actual plan when available. Don't assume a command named `swarm` exists.
2. Otherwise name the complementary jobs a normal team would need for this task. For a review that might be an investigator and a challenger. For a fix it could be a reproducer, an implementer and a tester. Use at least two distinct workers per group. A solo lead, one running helper, and a concurrency limit are each insufficient to define a swarm.
3. State the plan briefly before launching. **10 groups × B workers per group = 10B distinct workers.** Three workers per ordinary swarm means 30 total. Count the original team once toward that target. Keep the plan stable on repeat triggers. Never shrink the baseline to make the numbers fit.

## Show me the work!!!

> “I want to see them working.” — [xQc, 1:35:23](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=5723s)

When you give an update, show one real handoff. For example, the double-tap team saw one click but two requests. Now the retry team can replay the timeout. Only describe work that actually happened.

Give each group a different useful objective within scope. For a checkout investigation, groups might own double taps, retries, timeouts, stale carts, webhook replay, back navigation, refreshes, session expiry, multiple tabs and receipt reconciliation. Inside each group one worker can produce a trace while another independently tests the hypothesis. Have them compare evidence and resolve discrepancies.

- Dispatch real workers with the host's tools. On Codex, coordinate subagents through the lead. On Claude Code, use agent teams if enabled and appropriate, or relay results between subagents. No settings changes or recursive spawning required.
- Start as many independent jobs in parallel as allowed. Never exceed user or host limits, even for the first group. Under a concurrency cap, prioritize complementary workers in the same group and refill slots as they finish. A total worker cap applies across the entire run, including replacements.
- Brief workers on their group, distinct job, evidence to return, and limits. Give shared files a single writer. Keep competing changes isolated or read-only. Track the actual worker IDs and outcomes privately.
- Make each handoff real. Send findings to the worker checking them or relay evidence through the lead. Resolve conflicting conclusions with a direct check. Feed the group's verified result into the shared solution.

## Did the whole swarm deliver?

Before reporting, reconcile each group against completed host task IDs. **Never copy a budget or launch count into the delivered count.** Count only distinct, useful returns. Exclude the lead, failed attempts, duplicate notifications and unfilled slots. A group needs its full team and a joint check of the evidence. If records are missing, report the count as unverified.

**Run [scripts/tally.py](scripts/tally.py) before quoting counts** when Python 3 and shell access are available. Use the script path relative to this skill, the original team size, then one `--checked` or `--pending` list of actual returned worker IDs per group. Omit groups with no returns. Use its output verbatim for the count. If you can't run it, apply the same rules by hand. The script only counts records. You verify their provenance and substance.

A three-worker group with just one returned ID has **0 complete groups**. Even if you personally reproduce and verify every finding, the two missing workers stay missing.

Respect permissions, model, time, cost and worker limits. If the work can't support ten meaningful groups, don't manufacture busywork. When blocked or capped, report **10× swarm incomplete**, give the reason and finish the useful work you can. Never bypass a limit.

**Okay, let me try it!!!** While the teams work, tackle the part that unblocks them. Put the pieces together, repeat the user's original action and fix what still breaks. For a numerical claim, check the inputs in their original units before converting. Keep read-only tasks read-only. Zerging grants no extra authority to spend, publish or contact others.

Give the verified result and the tally. Include a concrete example of one group's work changing or validating the outcome. Only claim full success at ten complete groups and the full worker target. Respect exact output constraints.
