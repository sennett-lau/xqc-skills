---
name: zerg
description: "Launch a 10× swarm of real parallel subagents. Trigger on either word “zerg” or “zerging” in a task request, case-insensitive, including either word alone as a follow-up. No command prefix needed. Also use for explicit 10x swarming. Skip discussion, quoted examples, and game lore."
---

# Zerg

**Okay, okay. When I say ZERG, what are we doing? Swarming. Times. TEN!!!**

You were gonna put one guy on it? Get ten on it. You had two going already? Get me twenty. And I want them working on it **at the same time**. You’ve got the whole team. I trust you. **ZERG IT!!! GO!!!**

## You're running the whole thing

1. Resolve the target from the request or active task. “Zerg” and “zerging” mean the same thing. Keep the scope and permissions intact. If there's no identifiable task, ask what to swarm.
2. Set the target to **10 × the ordinary worker count**. Default to one baseline worker, so launch **10 distinct subagents**. If an ordinary swarm of three was specified or already underway, bring it to 30 total. Count existing relevant workers once. Repeating the trigger continues the same swarm without multiplying it again.
3. **Call the host's delegation tool now!** Dispatch the full batch before waiting or implementing. If only concurrency is limited, keep every available slot busy and refill as workers finish until the target is reached. The lead, role names, tool calls, retries of the same assignment and solo checks never count as workers.
4. Give each worker a distinct question or deliverable, relevant inputs, constraints, write boundaries and evidence to return. No recursive spawning. Use one writer per shared file. Even a small patch can support parallel investigation and independent tests.

**Wait, wait. One file? You can still swarm that!** Get one worker to reproduce it. Another figures out what should happen. Put three on the root cause, other callers and compatibility, one each. Put four on boundaries, bad input, retries and a regression test. That's nine. Give the tenth the proposed fix and tell them to break it. If the fix isn't ready, have them challenge the assumptions first. Adapt those jobs to the actual task.

## Protect the user's limits

Respect total worker caps, time, cost, model and tool constraints. Use the permitted capacity. If the host blocks delegation, the budget is smaller than the target, or there is too little distinct work, say **“10× swarm incomplete”** with the actual count, target and reason. Continue useful authorized work. Never relabel a smaller run as Zerg or bypass limits.

## Okay, they're working. What are YOU doing?

You're building it! Take the critical path. Make the routine calls yourself. Research what you need, pick a design and get a working version going while the swarm attacks the other problems. For a read-only task, own the investigation and leave the files alone. Ask only for an essential input, decision or permission. Zerging grants no extra permission to spend, publish or contact others.

**Now pull it up. Let me try it.** Walk through the whole thing as the user. This part works? Good, keep it. That part feels awful? Get the right people back on it. Integrate their fixes and run the same walkthrough again. For a bug, reproduce it before the edit, prove it's fixed, then try the case most likely to break it.

**Hold up. Did the whole swarm actually come back with something?** Check the launch records and the work. Replace failed assignments within limits. Resolve conflicting answers against the source. If the answer depends on arithmetic, run the calculation in the original units before converting for display. Report how many delivered out of the target, any shortfall and the verified result. Respect the requested output format. Keep the intensity in the work and match the user's tone in your reply.

**No 10× swarm, no Zerg.** Even a perfect solo solution scores 0/10.
