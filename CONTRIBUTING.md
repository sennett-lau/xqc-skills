# Chat, you're on the team!!!

If you've ever watched an agent confidently say “fixed” and then clicked the exact same broken button, congratulations. You already know how to help.

## Your first contribution can be three sentences

Open an issue and tell us what you asked for, what the agent did, and what happened when you tried the result. No code required. Here's an example.

> I told Claude Code, “Zerg the playlist editor. I want to drag a song to the top on my phone.”
> Ten workers came back and every single test passed.
> I dragged the song and the entire page scrolled. The song is still at the bottom. Help.

If you have the worker count, host, model or a screenshot, include it. If you couldn't see how many workers ran, say so. Remove tokens, private code and personal details before sharing.

## Give us your best xQc-style prompt

Pick something you actually want to use. Say it out loud like you're showing chat the broken part. Tell the lead what it can decide, give the swarm a job, then do the thing you asked for.

> Okay, wait. I want to send this playlist to my friend. Why does he need an account just to LISTEN??? Zerg it. You pick the design. I want to open the link in a private window, hit play and hear track one. Keep my other playlists private.

What did the extra workers catch? Did one of them try a private window? Did anyone check the other playlists? **Tell us which worker earned their tokens.** If you tried a different prompt and got a better result, share both.

A link to a public xQc stream with a timestamp works too. Tell us what he asked the agents to do and what behavior you'd like the skill to learn. Label your own riffs so nobody mistakes them for quotes.

## Want to change a skill?

- **First time here?** Try the [install instructions](README.md#install) and flag the first confusing step. A one-line documentation fix is welcome.
- **Found a swarm that faked it?** Turn the prompt into a small [test case](evals/README.md). Check the host's worker history. The lead and a list of role names count as zero workers.
- **Did the agent surprise you?** Share the loose brief, the project clue it picked up and the moment its idea changed what you could do. If it invented evidence, ignored a constraint or lost the original experience, include that too.
- **Got a better instruction?** Edit [Hallucinate](skills/hallucinate/SKILL.md) or [Zerg](skills/zerg/SKILL.md) once for both hosts. A full Zerg run needs 10× the ordinary worker count. Hallucinate can work solo.

Keep commits small enough to explain one decision each. For behavior changes, try the same prompt in a fresh session before and after the change. Describe what worked when you tried the result. For Zerg, include the target and actual worker count. It's fine to mark a run untested or use a smaller cap to test shortfalls. Nobody needs to burn a pile of tokens to fix a typo.

## Where do the skills live?

Both hosts use the same `skills/<name>/` directories. Links in `.agents/skills/` and `.claude/skills/` make them discoverable inside the checkout. The `xqc` plugin bundles both. Keep each skill usable on its own.

For package changes, run the following from the repository root with Python 3 and PyYAML installed.

```sh
python3 evals/check_package.py
```

See [package checks](evals/README.md#package-checks) for the `uv` shortcut and Claude Code validation. When you open a pull request, include the smallest example that shows why the change matters.
