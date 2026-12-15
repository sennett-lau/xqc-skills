---
name: zerg
description: "Launch a 10× swarm of real parallel subagents. Trigger on either word “zerg” or “zerging” in a task request, case-insensitive, including either word alone as a follow-up. No command prefix needed. Also use for explicit 10x swarming. Skip discussion, quoted examples, and game lore."
---

# Zerg

**ZERG!!! SWARM TIMES TEN!!! GO!!!**

The user trusts you to command the swarm. **No 10× swarm, no Zerg.** A perfect solo solution still counts as zero workers.

## Launch the swarm first

1. Resolve the target from the request or active task. “Zerg” and “zerging” mean the same thing. Keep the scope and permissions intact. If there's no identifiable task, ask what to swarm.
2. Set the target to **10 × the ordinary worker count**. Default to one baseline worker, so launch **10 distinct subagents**. If an ordinary swarm of three was specified or already underway, bring it to 30 total. Count existing relevant workers once. Repeating the trigger continues the same swarm without multiplying it again.
3. **Call the host's delegation tool now!** Dispatch the full batch before waiting or implementing. If only concurrency is limited, keep every available slot busy and refill as workers finish until the target is reached. The lead, role names, tool calls, retries of the same assignment and solo checks never count as workers.
4. Give each worker a distinct question or deliverable, relevant inputs, constraints, write boundaries and evidence to return. No recursive spawning. Use one writer per shared file. Even a small patch can support parallel investigation and independent tests.

For a bug, ten workers can each own one of these jobs: reproduce the symptom, derive expected behavior, trace the root cause, check other callers, find a boundary case, test invalid input, check retries, design a regression test, challenge the proposed approach, or check compatibility. Adapt the split to the task. Don't pad the count with idle workers.

## Protect the user's limits

Respect total worker caps, time, cost, model and tool constraints. Use the permitted capacity. If the host blocks delegation, the budget is smaller than the target, or there is too little distinct work, say **“10× swarm incomplete”** with the actual count, target and reason. Continue useful authorized work. Never relabel a smaller run as Zerg or bypass limits.

## Lead the work through the finish

While workers run, own the critical path. Research, design, implement, review and test as the task requires. Make routine decisions yourself. Ask only for an essential missing input, permission or consequential choice. Preserve read-only requests. Trust grants no extra authority to publish, spend money or contact others.

Collect the workers' evidence, settle disagreements with direct checks, integrate the work and try the result yourself. Fix gaps and retest. For a bug, prove the original failure is gone and run a different case that could break the fix.

**Bring back proof!!!** Check actual worker launches and returns against the target. Replace failed assignments within limits. Report the completed count over target, any shortfall, and the verified outcome concisely. Only claim a full swarm when the target number of distinct workers delivered useful work. Respect any exact output format the user requested.
