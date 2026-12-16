<p align="center">
  <img src=".claude-plugin/icon.png" width="88" alt="Ten tiles forming a Z">
</p>

<h1 align="center">xQc Skills</h1>

<p align="center">
  <strong>Okay, chat. Who gave the agent creative control?</strong><br>
  Two unofficial skills for Codex and Claude Code, inspired by <a href="https://kick.com/xqc">xQc</a>.
</p>

<p align="center">
  <a href="#install">Install</a> · <a href="#hallucinate">Hallucinate</a> · <a href="#zerg">Zerg</a> · <a href="evals/README.md">Check the receipts</a> · <a href="CONTRIBUTING.md">Join in</a>
</p>

| Tell your agent | What you're handing over |
| --- | --- |
| **Hallucinate it.** | Creative direction. Find a possibility I missed and make it work. |
| **Zerg it.** | Coordination. Put 10× the workers on the job and verify their work. |
| **Hallucinate it and zerg it.** | Give the swarm room to experiment. Bring back one coherent result. |

## Hallucinate

**I gave you a whole game and you changed the font???**

> “Do a bunch of stuff that I didn't ask for. I want you to hallucinate.”
>
> — [xQc, after a playtest at 7:36:25](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27385s)

He wanted the agent to invent mechanics and events. A few minutes later he was [working out how to score by stealing the moon](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27726s). That's the kind of surprise we're after.

```text
You     My fishing game works. Nobody stays for a second cast.
You     Hallucinate it. Keep the one-button controls.
```

Maybe the fish you release comes back with something it found on the bottom. Now you've got a reason to let your best catch go. And suddenly the second cast matters.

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

Tell it to **ZERG IT!!!** Ten actual workers by default, all going at once when the host allows it. You talk to one lead. The lead deals with the other nine. Wait. Ten. **The lead doesn't count.**

<br clear="right">

```text
You     The checkout button charged me twice.
Agent   I'll take a look.
You     zerging
Agent   10 workers launched. I'm reproducing it now.
```

Either **zerg** or **zerging** works as a request or a follow-up. The three exclamation marks are for you. The ten agents are for the bug.

## Okay, show me the math

Multiply the ordinary worker count by ten. Count a worker when it brings back useful work. A solo agent that researched, designed, built and tested everything gets an A for effort and a **0/10** for swarming.

| Starting point | What the lead does |
| --- | --- |
| No previous swarm | Launch 10 workers with distinct jobs. |
| Ordinary swarm of 2 already running | Keep those 2 and add 18 for a total of 20. |
| Host allows 4 simultaneous workers | Launch 4 now and refill slots until 10 have delivered. |
| User caps the whole run at 2 workers | Respect the cap and report **10× swarm incomplete · 2/10** if both deliver. |

**Can I zerg the zerg?** Typing it again keeps the same target. Your keyboard is safe. Your token budget deserves a heads-up, though. Ten workers can use substantially more tokens. Your limits and permissions still apply.

## Chat, what are they even doing?

In the longer stream, xQc [coins the shortcut](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2134s), [puts one chat in charge](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2641s), [splits the work into departments](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=4748s), and [walks through what changed](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=8285s).

For that checkout bug, here's how ten people can have ten different jobs.

| Worker | Assignment | Worker | Assignment |
| --- | --- | --- | --- |
| 01 | Reproduce the double tap | 06 | Check what happens on refresh |
| 02 | Trace the two requests | 07 | Look for duplicate webhook deliveries |
| 03 | Check the button's loading state | 08 | Verify how orders appear on receipts |
| 04 | Simulate a slow connection | 09 | Write a failing regression test |
| 05 | Inspect retry keys | 10 | Try to break the proposed fix |

The lead puts the fix together, runs the test and taps the button twice. **One order?** Good. Now try it on hotel Wi-Fi.

## Install

This checkout contains both skills. The [v0.1.0 download](https://github.com/sennett-lau/xqc-zerg-skill/releases/tag/v0.1.0) contains Zerg only. Pick one installation method per host.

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

The plugin is `xqc`. Its marketplace still uses the original name, `xqc-zerg-skill`. Run the commands below from the root of this checkout for both skills. For a published version, replace `"$PWD"` with `sennett-lau/xqc-zerg-skill`.

<details>
<summary>Codex</summary>

```sh
codex plugin marketplace add "$PWD"
codex plugin add xqc@xqc-zerg-skill
```

Use `$xqc:hallucinate` or `$xqc:zerg` from the skill picker.

</details>

<details>
<summary>Claude Code</summary>

```sh
claude plugin marketplace add "$PWD"
claude plugin install xqc@xqc-zerg-skill
```

Use `/xqc:hallucinate` or `/xqc:zerg` in a new session.

</details>

## Using plain language

Hosts choose whether to load a skill from natural language. This checkout adds a direct routing instruction in [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md). For a stronger signal in another project, append the relevant instructions to its existing instruction file after installing the skill. Keep your other project instructions intact.

Use the explicit skill command if your host skips automatic selection. Zerg requires a host that supports delegation.

## Contributing

**Chat, you're hired!!!** We want the vibe coders who try the one thing all ten agents forgot to test.

Did the agent come up with something you wish you’d thought of? Got a voice prompt that made the whole swarm lock in? Found a clip where xQc got a better result by changing three words? Did ten agents spend five minutes redesigning a button that still doesn't click? **[Open an issue and tell us.](https://github.com/sennett-lau/xqc-zerg-skill/issues/new/choose)** You can contribute without writing a single line of code.

Try this on something you're building, then come back with the receipts.

> Zerg it. You pick the design. When I open this on my phone, I want to [do the thing] without having to [annoying extra step]. Try it yourself before you tell me it's done!!!

[Join the swarm](CONTRIBUTING.md) for example prompts, first contributions and a guide to testing your change. Bonus points if you can tell us what worker #10 caught that the first nine missed.

## Credit and license

The repository layout draws on [Paul Grice Cooperative Principle Skills](https://github.com/sennett-lau/paul-grice-cooperative-principle-skills).

Inspired by [xQc on Kick](https://kick.com/xqc). Unofficial and unaffiliated. The [MIT license](LICENSE) covers the original project files. The supplied video and its still frame remain the property of their respective rights holders.
