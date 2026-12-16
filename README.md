<p align="center">
  <img src=".claude-plugin/icon.png" width="88" alt="Ten tiles forming a Z">
</p>

<h1 align="center">Zerg</h1>

<p align="center">
  <strong>Excuse me? You sent ONE agent?</strong><br>
  A 10× swarm for Codex and Claude Code, inspired by <a href="https://kick.com/xqc">xQc</a>.
</p>

<p align="center">
  <a href="#install">Install</a> · <a href="media/121106.mp4">Watch the clip</a> · <a href="skills/zerg/SKILL.md">Read the skill</a> · <a href="evals/README.md">Check the receipts</a> · <a href="CONTRIBUTING.md">Join the swarm</a>
</p>

<a href="media/121106.mp4"><img align="right" src="media/zerg.jpg" width="144" alt="Watch xQc explain zerging in the original 22-second clip"></a>

> “These people are living in the past. I am making something new.”
>
> — [xQc, seconds before inventing a new way to spend tokens](media/121106.mp4)

Okay, so you asked your agent to swarm it. It made a list of ten jobs. Then it sat there and did all ten by itself.

**Brother. That's a to-do list.**

Tell it to **ZERG IT!!!** If your usual swarm is three agents working together, give me ten teams of three. That's thirty workers. And yes, I'm about to ask what they actually did for each other.

<br clear="right">

```text
You     The checkout button charged me twice.
Agent   I'll take a look.
You     zerging
Agent   A normal team reproduces, traces and tests. Ten teams × 3 = 30.
        The first team is checking double taps while another traces retries.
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

In the longer stream, xQc [coins the shortcut](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2134s), [puts one chat in charge](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2641s), [splits the work into departments](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=4748s), and [walks through what changed](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=8285s).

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

Pick one method per host. [Download the latest release](https://github.com/sennett-lau/xqc-zerg-skill/releases/latest) for the standalone skill, or [install the plugin](#install-as-a-plugin) directly from GitHub.

### Copy the skill

Unzip the `zerg` release asset and put the entire `zerg/` folder in `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. If you already have a skill named `zerg`, check it before copying.

If you cloned this repository, you can run the commands below from its root instead.

For [Codex](https://developers.openai.com/codex/skills/), run

```sh
mkdir -p ~/.agents/skills
cp -R skills/zerg ~/.agents/skills/
```

For [Claude Code](https://code.claude.com/docs/en/skills), run

```sh
mkdir -p ~/.claude/skills
cp -R skills/zerg ~/.claude/skills/
```

For one project, use its `.agents/skills/` or `.claude/skills/` directory instead. Start a fresh session and invoke **`$zerg`** in Codex or **`/zerg`** in Claude Code. Natural language selection depends on the host.

### Install as a plugin

`xqc` is the unofficial plugin, `xqc-zerg-skill` is the marketplace, and `zerg` is the skill. That's why you install `xqc@xqc-zerg-skill` and call `$xqc:zerg` in Codex or `/xqc:zerg` in Claude Code.

<details>
<summary>Codex</summary>

```sh
codex plugin marketplace add sennett-lau/xqc-zerg-skill
codex plugin add xqc@xqc-zerg-skill
```

Use `$xqc:zerg` from the skill picker. Codex can also show this qualified name when working inside this plugin's own checkout.

</details>

<details>
<summary>Claude Code</summary>

```sh
claude plugin marketplace add sennett-lau/xqc-zerg-skill
claude plugin install xqc@xqc-zerg-skill
```

Use `/xqc:zerg` in a new session.

</details>

## Make both words reliable in your project

Hosts choose whether to load a skill from natural language. This checkout adds a direct routing instruction in [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md). For a stronger signal in another project, append that paragraph to its existing instruction file after installing the skill. Keep your other project instructions intact.

Use the explicit skill command if your host skips automatic selection. A skill can direct a host to dispatch workers, but the host must provide the delegation tools. Check the actual launches and results.

## Contributing

**Chat, you're hired!!!** We want the vibe coders who try the one thing all ten agents forgot to test.

Got a voice prompt that made the whole swarm lock in? Found a clip where xQc got a better result by changing three words? Did ten agents spend five minutes redesigning a button that still doesn't click? **[Open an issue and tell us.](https://github.com/sennett-lau/xqc-zerg-skill/issues/new/choose)** You can contribute without writing a single line of code.

Try this on something you're building, then come back with the receipts.

> Zerg it. You pick the design. When I open this on my phone, I want to [do the thing] without having to [annoying extra step]. Try it yourself before you tell me it's done!!!

[Join the swarm](CONTRIBUTING.md) for example prompts, first contributions and a guide to testing your change. Bonus points if you can tell us which finding changed another group’s mind.

## Credit and license

The repository layout draws on [Paul Grice Cooperative Principle Skills](https://github.com/sennett-lau/paul-grice-cooperative-principle-skills).

Inspired by [xQc on Kick](https://kick.com/xqc). Unofficial and unaffiliated. The [MIT license](LICENSE) covers the original project files. The supplied video and its still frame remain the property of their respective rights holders.
