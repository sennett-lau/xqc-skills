<p align="center">
  <img src=".claude-plugin/icon.png" width="88" alt="Ten tiles forming a Z">
</p>

<h1 align="center">xQc Skills</h1>

<p align="center">
  <strong>“Just full send, swarm, hallucinate, and have some fun for once.”</strong><br>
  <a href="https://www.youtube.com/watch?v=9Ua34HrWjXc&amp;t=27416s">xQc, 7:36:56</a>
</p>

<p align="center">
  Two unofficial skills for Codex and Claude Code, inspired by <a href="https://kick.com/xqc">xQc</a>.
</p>

<p align="center">
  <a href="#install">Install</a> · <a href="#hallucinate">Hallucinate</a> · <a href="#zerg">Zerg</a> · <a href="evals/README.md">Check the receipts</a> · <a href="CONTRIBUTING.md">Join in</a>
</p>

| Tell your agent | What you're handing over |
| --- | --- |
| **Hallucinate it.** | Creative direction. Find a possibility I missed and make it work. |
| **Zerg it.** | Coordination. Send ten teams the size of your usual swarm. Check what they did together. |
| **Hallucinate it and zerg it.** | Give the swarm room to experiment. Bring back one coherent result. |

## Hallucinate

On stream, xQc [asks the agent to make up new mechanics](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27385s). Three minutes later he [wants a playable build](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27569s). By [7:42:06](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27726s) he's worked out how to steal the moon and shoot it from downtown for extra points.

**Excuse me. We can shoot a THREE with the MOON???**

Here's our version with a fishing rod. The sample chats below are made up. The linked quotes are xQc's.

```text
You     My fishing game works. Nobody stays for a second cast.
You     Hallucinate it. Keep the one-button controls.
Agent   Hold the button to let your first fish go. Cast again.
You     Wait. Is that MY fish?
Agent   Yeah. What's it got in its mouth?
```

That rusty key on the lake bed was background art. Now you've got a reason to throw back the biggest catch of your life. And a reason to find the lock.

[Hallucinate](skills/hallucinate/SKILL.md) looks for clues in the project, picks a direction, builds it and tries it. Use it outside games too. A playlist editor might let you audition the transition between two songs by dragging one over the other. Ask for **ideas only** to get a pitch without edits.

The creative license covers new ideas. Facts, sources, test results and claims about what you wanted still need evidence. Hallucinate runs independently. Add **zerg** when you also want the 10× swarm.

## Zerg

**Excuse me? You sent ONE agent?** [Read the skill](skills/zerg/SKILL.md)

<a href="media/121106.mp4"><img align="right" src="media/zerg.jpg" width="144" alt="Watch xQc explain zerging in the original 22-second clip"></a>

> “These people are living in the past. I am making something new.”
>
> — [xQc, seconds before inventing a new way to spend tokens](media/121106.mp4)

Okay, so you asked your agent to swarm it. It made a list of ten jobs. Then it sat there and did all ten by itself.

**Brother. That's a to-do list.**

At [0:08 in the clip](media/121106.mp4#t=8), xQc calls it **“swarming times ten.”** A few seconds later he drives it home with **“When I say zerg it, you 10x the efforts.”**

Here's how this skill counts it. If three agents normally work together, that's **one** swarm. **ZERG IT!!!** Ten teams of three. Thirty workers. The coordinator doesn't count.

<br clear="right">

```text
You     The checkout button charged me twice.
Agent   I'll take a look.
You     zerging
Agent   A normal team reproduces, traces and tests. Ten teams × 3 = 30.
        The first team caught two requests from ONE tap.
        The retry team replayed the timeout. Same order, second charge.
```

Either **zerg** or **zerging** works as a request or a follow-up. The exclamation marks are for you. The multiplication is for the agent.

## Okay, show me the math

Start with **one normal swarm for this task**. Use the team you specified, an existing swarm, or the complementary jobs the task needs. Give ten groups separate objectives. Each group shares evidence and checks its result. The lead combines them and verifies the whole thing.

| Starting point | What counts |
| --- | --- |
| Review with an investigator and a challenger | 10 pairs, 20 distinct workers |
| Three-person swarm already running | Keep that team and add nine more, 30 workers total |
| Four concurrent slots, 30 workers needed | Refill slots as workers finish. The target stays 30. |
| Ten workers total allowed, three per group | At most 3/10 complete groups and 10/30 workers. Report the shortfall. |

**Ten solo agents walked into a chat. How many swarms came out?** Zero if nobody checked anyone else's work. Ten lists and a summary don't qualify.

There is no shared `/swarm` command required. [Codex subagents](https://developers.openai.com/codex/subagents/) can pass findings through the lead. [Claude Code teams](https://code.claude.com/docs/en/agent-teams) can coordinate directly when enabled. Ordinary Claude Code subagents can also work through the lead. If a project already defines a Swarm workflow, use it to size and organize one team.

**Can I zerg the zerg?** Repeating the trigger keeps the original target. This can consume a lot of tokens. Set a total worker budget if you need one. The lead must respect that budget and disclose any shortfall.

## Chat, what are they even doing?

Watch xQc [define zerging for his agent](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2134s), then [spot just three agents working](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2353s). Later he wants to [see each department at work](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=5723s). That's why Zerg checks actual worker returns and asks what changed hands.

For that checkout bug, each group gets a different question. In each trio, one worker reproduces the behavior, one traces the cause, and one challenges the explanation with a test. If a trace rules out a double tap, the lead sends the timing evidence to the retry group.

| Group | Assignment | Group | Assignment |
| --- | --- | --- | --- |
| 01 | Reproduce the double tap | 06 | Check what happens on refresh |
| 02 | Trace the two requests | 07 | Look for duplicate webhook deliveries |
| 03 | Check the button's loading state | 08 | Verify how orders appear on receipts |
| 04 | Simulate a slow connection | 09 | Write a failing regression test |
| 05 | Inspect retry keys | 10 | Try to break the proposed fix |

The lead puts the fix together, runs the test and taps the button twice. **One order?** Good. Now try it on hotel Wi-Fi.

## Install

This checkout contains both skills. The [v0.1.0 download](https://github.com/sennett-lau/xqc-skills/releases/tag/v0.1.0) contains the original Zerg only. Use this checkout or the plugin for Hallucinate and the ten-team version of Zerg. Pick one installation method per host.

### Copy the skills

Run the commands from the root of this checkout. You can leave out either skill. Check for existing folders with the same names before copying.

For [Codex](https://developers.openai.com/codex/skills/), run

```sh
mkdir -p ~/.agents/skills
cp -R skills/zerg skills/hallucinate ~/.agents/skills/
```

For [Claude Code](https://code.claude.com/docs/en/skills), run

```sh
mkdir -p ~/.claude/skills
cp -R skills/zerg skills/hallucinate ~/.claude/skills/
```

For one project, use its `.agents/skills/` or `.claude/skills/` directory instead. In a fresh session, use `$hallucinate` or `$zerg` in Codex and `/hallucinate` or `/zerg` in Claude Code. Natural language selection depends on the host.

### Install as a plugin

The plugin is `xqc` and the marketplace is `xqc-skills`. The commands below install from GitHub. To try an unmerged branch, run them from the root of that checkout with `"$PWD"` in place of `sennett-lau/xqc-skills`.

<details>
<summary>Codex</summary>

```sh
codex plugin marketplace add sennett-lau/xqc-skills
codex plugin add xqc@xqc-skills
```

Use `$xqc:hallucinate` or `$xqc:zerg` from the skill picker.

</details>

<details>
<summary>Claude Code</summary>

```sh
claude plugin marketplace add sennett-lau/xqc-skills
claude plugin install xqc@xqc-skills
```

Use `/xqc:hallucinate` or `/xqc:zerg` in a new session.

</details>

## Using plain language

Hosts choose whether to load a skill from natural language. This checkout adds a direct routing instruction in [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md). For a stronger signal in another project, append the relevant instructions to its existing instruction file after installing the skill. Keep your other project instructions intact.

Use the explicit skill command if your host skips automatic selection. Zerg requires a host that supports delegation.

## Contributing

**Chat, you're hired!!!** We want the vibe coders who try the one thing every team forgot to test.

Did the agent come up with something you wish you’d thought of? Got a voice prompt that made the whole swarm lock in? Found a clip where xQc got a better result by changing three words? Did ten teams spend five minutes redesigning a button that still doesn't click? **[Open an issue and tell us.](https://github.com/sennett-lau/xqc-skills/issues/new/choose)** You can contribute without writing a single line of code.

Try this on something you're building, then come back with the receipts.

> Zerg it. You pick the design. When I open this on my phone, I want to [do the thing] without having to [annoying extra step]. Try it yourself before you tell me it's done!!!

[Join the swarm](CONTRIBUTING.md) for example prompts, first contributions and a guide to testing your change. Bonus points if you can tell us which finding changed another group’s mind.

## Credit and license

The repository layout draws on [Paul Grice Cooperative Principle Skills](https://github.com/sennett-lau/paul-grice-cooperative-principle-skills).

Inspired by [xQc on Kick](https://kick.com/xqc). Unofficial and unaffiliated. The [MIT license](LICENSE) covers the original project files. The supplied video and its still frame remain the property of their respective rights holders.
