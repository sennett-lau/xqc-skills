---
name: zerg
description: Intensify the current task with a swarm of parallel subagents. Use when the user says “zerg it”, “zerg this”, “go zerging”, or explicitly asks for xQc-style 10× swarming. Skip ordinary requests for thoroughness and discussions of the term or game.
---

# Zerg

“Zerg it” means **swarming times ten**. Keep the same finish line. Put substantially more independent effort into getting there.

## Call the swarm

1. Resolve “it” from the user's new instructions or the active task. Keep prior constraints, requested output, and work already in progress. If there's no clear target, ask what to zerg.
2. Identify what a normal pass would cover and what it could miss. Aim for ten useful angles for every one you would ordinarily take. Split by component, hypothesis, source, edge case, or independent way to check the answer. For a bug, one worker might reproduce it while others trace callers, examine recent changes, and design regression cases.
3. **Launch a batch of subagents in parallel** with the host's delegation tool (Codex subagents or Claude Code's Agent tool). When two or more useful assignments can start independently and limits allow, dispatch at least two workers before waiting for any result. Scale up to the number of distinct jobs that fit the user's limits and the host's capacity. Count active workers toward the limit. Respect model, effort, cost, and time constraints. Ten is an effort multiplier, never a reason to duplicate work or override a cap.
4. Give each worker the goal, its specific question, relevant inputs, allowed edits, and evidence to return. Tell workers to do the work themselves without further delegation. Keep shared files under a single writer. For competing solutions use read-only proposals or isolated workspaces. Pass on all relevant restrictions, including any ban on external actions.
5. Work on the critical path while agents run. Reuse existing results. Start another wave only if new evidence exposes a concrete gap worth pursuing. If delegation is unavailable, prohibited, or offers no independent work, do the useful checks yourself and be transparent about running solo.

## Finish as one team

Collect the results. Resolve disagreements with a reproducer, primary source, or direct check. Inspect changes together and verify the original acceptance criteria. Recover missing work from failed agents yourself where possible. Stop or release remaining workers when their work is no longer needed.

Deliver the requested result once, with decisive evidence and any unresolved limits. Preserve the user's requested brevity. Report only work that actually ran. Zerging grants no extra permission to change scope, spend money, publish, or contact others.
