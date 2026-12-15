<p align="center">
  <img src=".claude-plugin/icon.png" width="88" alt="Ten tiles forming a Z">
</p>

<h1 align="center">Zerg</h1>

<p align="center">
  <strong>“Swarming times ten.”</strong> — <a href="https://kick.com/xqc">xQc</a><br>
  10× the workers. One lead. One verified result.<br>
  For Codex and Claude Code.
</p>

<a href="media/121106.mp4"><img align="right" src="media/zerg.jpg" width="144" alt="Watch xQc explain zerging in the original 22-second clip"></a>

**ZERG!!! SWARM TIMES TEN!!! GO!!!** Say **zerg** or **zerging** in a request, or send either word on its own to crank up the current task. No command prefix or punctuation required.

```text
zerg the checkout flow. Make it work on my phone.
```

```text
Zerging!!! Find out why the import sometimes runs twice. Read-only.
```

[Watch xQc explain the shortcut · 22 seconds](media/121106.mp4) · [Read the skill](skills/zerg/SKILL.md)

<br clear="right">

## What counts as a 10× swarm?

**Ten real subagents by default.** The lead dispatches the swarm first, works alongside it, checks what came back and reports how many workers delivered. Research, design, building and QA are jobs for the team. Doing all four alone still scores **0/10**.

| Starting point | What the lead does |
| --- | --- |
| No previous swarm | Launch 10 workers with distinct jobs. |
| Ordinary swarm of 2 already running | Keep those 2 and add 18 for a total of 20. |
| Host allows 4 simultaneous workers | Launch 4 now and refill slots until 10 have delivered. |
| User caps the whole run at 2 workers | Respect the cap and report **10× swarm incomplete · 2/10** if both deliver. |

The lead counts useful results from distinct workers. A written list of ten roles earns zero. Repeating “zerg” on the same task keeps the original target. **More workers can use substantially more tokens.** Your scope, permissions and budget still apply.

## From the stream to the skill

In the longer stream, xQc [coins the shortcut](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2134s), [puts one chat in charge of the swarm](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2641s), and [describes walking through each round of changes](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=8285s).

For mobile checkout, give ten workers ten questions. Can users complete the flow with the keyboard open? What happens on a double tap? Does a retry preserve the cart? Can the price change mid-checkout? Does a timeout leave a pending order? Can a screen reader announce errors? Does back navigation lose data? Is the confirmation accurate? Can an expired session recover? Which regression tests would catch these failures?

While they investigate, the lead builds the flow, integrates the answers, and tries it firsthand. If a retry loses the cart, **fix it and run the whole flow again!**

## Install

Pick one method per host. **Copy the skill** for the shortest command, or use a plugin manager for a tracked installation. Run the commands from the root of this checkout.

### Copy the skill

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

If you already have a skill named `zerg`, check it before copying. For one project, use its `.agents/skills/` or `.claude/skills/` directory instead. Start a fresh session and invoke **`$zerg`** in Codex or **`/zerg`** in Claude Code. Natural language selection depends on the host.

### Install as a plugin

<details>
<summary>Codex</summary>

```sh
codex plugin marketplace add "$PWD"
codex plugin add xqc-zerg@xqc-zerg-skill
```

Use `$xqc-zerg:zerg` from the skill picker. Codex can also show this qualified name when working inside this plugin's own checkout.

</details>

<details>
<summary>Claude Code</summary>

```sh
claude plugin marketplace add "$PWD"
claude plugin install xqc-zerg@xqc-zerg-skill
```

Use `/xqc-zerg:zerg` in a new session.

</details>

## Make both words reliable in your project

Hosts choose whether to load a skill from natural language. For a stronger signal, add this instruction to your project's `AGENTS.md` for Codex or `CLAUDE.md` for Claude Code after installation.

> When the user directs you to **zerg** or **zerging**, including either word alone as a follow-up, load and follow the installed `zerg` skill before starting work. Match either word regardless of capitalization or punctuation. Skip questions about the word, quoted examples and game lore. If the skill is unavailable, disclose that. Never count solo work as a swarm.

Use the explicit skill command if your host skips automatic selection. A skill can direct a host to dispatch workers, but the host must provide the delegation tools. Check the actual launches and results.

## Contributing

Edit [skills/zerg/SKILL.md](skills/zerg/SKILL.md) once. Both plugin manifests use that directory, and the project discovery folders link to it. The skill needs no runtime dependencies, API keys, hooks, or changes to your agent instructions.

Keep each commit small enough to explain one decision. For a behavior change, show the prompt that exposed the problem, change the instruction, then record what happened on a fresh run. Keep unrelated packaging and artwork in separate commits so readers can follow the skill's evolution.

See [the test prompts and checks](evals/README.md) to reproduce the evaluation. The repository layout draws on [Paul Grice Cooperative Principle Skills](https://github.com/sennett-lau/paul-grice-cooperative-principle-skills).

## Credit and license

Inspired by [xQc on Kick](https://kick.com/xqc). Unofficial and unaffiliated. The [MIT license](LICENSE) covers the original project files. The supplied video and its still frame remain the property of their respective rights holders.
