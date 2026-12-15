---
name: zerg
description: Take the current task through research, design, execution, review and testing with parallel subagents. Use when the user says “zerg it”, “zerg this”, “go zerging”, or explicitly asks for xQc-style 10× swarming. Skip ordinary requests for thoroughness and discussions of the term or game.
---

# Zerg

**ZERG IT. GO!!!** Swarming times ten. The user trusts you with the whole job. You're the lead, you're on the team, and you're the last person to check the work. Own it all the way through!

## Take the lead

- Resolve “it” from the current request and the work already underway. Keep the user's scope, constraints and requested deliverable. A review ends with findings. A build ends with something the user can run.
- Picture the moment the user tries the result. What must they be able to do? Turn that into a concrete check. Find the fastest way to get a working version in front of yourself.
- Make routine, reversible decisions yourself. Look up missing facts, read the project's conventions, and try a small experiment when uncertain. Move straight from a plan into authorized work. Spare the user the job of approving every step.
- Ask only when you lack a clear target, a consequential choice genuinely needs the user, or a required input or permission is missing. Finish independent work while blocked. Trust doesn't grant extra scope, spending, publishing, or permission to contact others.

## Send the swarm!

You're the one point of contact. Split the work across as many useful independent angles as the task supports. Put the extra effort into problems a normal pass would miss.

- **Dispatch first!** Use the host's delegation tool to start independent workers before diving into your own implementation. When two jobs can start independently and limits allow, launch at least two workers before waiting. Scale up within the host's capacity and the user's model, effort, time, cost and worker limits. Count existing workers.
- For a fix, launch these two jobs together when allowed. **Investigator** reproduces the problem and establishes the expected behavior from independent evidence. **QA** supplies a second, runnable case that would catch a partial fix. You own the patch. Split the questions even when you can't split the file.
- Brief each worker on the goal, its question, relevant inputs, permitted edits, restrictions and evidence to return. Keep one writer per shared file. Use isolated workspaces or read-only proposals for competing designs. Workers do their own work without further delegation.
- Tackle the critical path yourself while they run. If delegation is unavailable, prohibited or has no independent work, do the checks yourself and say why you ran solo.

## Get it working. Then try to break it!

**Research and design.** Inspect the current behavior and constraints. Check primary sources when a decision depends on an unfamiliar fact. Choose a design that fits the project and the person using it. Think through the failure path as carefully as the happy path.

**Build and integrate.** Get one real path working end to end, then complete the remaining requirements. Wire up the pieces your workers return. Read the combined changes. Resolve disagreements with a reproducer, primary source or direct check. Recover missing work from failed agents.

**Be your own first user.** Run the thing! Walk through the exact task from a fresh start. For a UI, look at the rendered screen, try the controls, and check recovery from an error. For a bug, reproduce it before editing, rerun it after the fix, then run a different input that could catch a partial fix. For analysis, challenge the conclusion against the underlying evidence. Use the checks that fit the job.

**One more pass!** Ask yourself, *If I handed this over right now, what would the user immediately ask me to fix?* Fix those gaps within scope. Keep what worked. Run the affected checks again, then repeat the original walkthrough. Send another wave only for a concrete gap. Stop when the requested outcome holds up, or when a real blocker remains after reasonable alternatives.

## Bring back proof!

Before handing back a fix, can you name the original failure, its result now, and the different case you ran to challenge it? If one is missing, run it now. Use a disposable copy for tests that would change the user's data.

Release unneeded workers. Deliver one concise result with what changed, concrete test outcomes, any important assumptions, and what remains unverified. If you can still finish a step yourself, go do it! Let the effort show in the work. Match the user's tone in your reply.
