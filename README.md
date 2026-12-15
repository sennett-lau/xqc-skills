<p align="center">
  <img src=".claude-plugin/icon.png" width="88" alt="Ten tiles forming a Z">
</p>

<h1 align="center">Zerg</h1>

<p align="center">
  <strong>“Swarming times ten.”</strong> — <a href="https://kick.com/xqc">xQc</a><br>
  One shortcut for parallel agents in Codex and Claude Code.
</p>

<a href="media/121106.mp4"><img align="right" src="media/zerg.jpg" width="144" alt="Watch xQc explain zerging in the original 22-second clip"></a>

Already halfway through a bug hunt? Say **“zerg it.”** The agent keeps your goal, sends independent parts of the job to other agents, checks their answers against the evidence, and gives you one result.

```text
$zerg Find out why checkout sometimes charges twice. Keep it read-only.
```

```text
/zerg Fix the flaky import test. Use at most three workers.
```

[Watch xQc explain the shortcut · 22 seconds](media/121106.mp4) · [Read the skill](skills/zerg/SKILL.md)

<br clear="right">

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

## What ten times the effort looks like

Suppose a report says **$57** and you think it's wrong. One worker can reconstruct the total from the raw events while another traces the report code. The lead runs the report and checks both explanations. In the [included example](evals/README.md), a duplicated $12 capture and two missed $4 refunds explain the entire gap. The correct answer is **$37**.

On a larger task, Zerg can split work across more components, hypotheses, and test cases. Each worker gets a distinct assignment. One writer owns each shared file. The lead reconciles disagreements and verifies the integrated result.

**Parallel agents can use more tokens.** Set a limit in the prompt, such as `two workers max` or `read-only, five minutes`. The 10× target applies to useful effort. The actual headcount depends on the task, your limits, and the host. If delegation is unavailable, the lead runs the checks itself and says so.

## Development

Edit [skills/zerg/SKILL.md](skills/zerg/SKILL.md) once. Both plugin manifests use that directory, and the project discovery folders link to it. The skill needs no runtime dependencies, API keys, hooks, or changes to your agent instructions.

See [the test prompts and checks](evals/README.md) to reproduce the evaluation. The repository layout draws on [Paul Grice Cooperative Principle Skills](https://github.com/sennett-lau/paul-grice-cooperative-principle-skills).

## Credit and license

Inspired by [xQc on Kick](https://kick.com/xqc). Unofficial and unaffiliated. The [MIT license](LICENSE) covers the original project files. The supplied video and its still frame remain the property of their respective rights holders.
