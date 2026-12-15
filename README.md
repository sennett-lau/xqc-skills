<p align="center">
  <img src=".claude-plugin/icon.png" width="88" alt="Ten tiles forming a Z">
</p>

<h1 align="center">Zerg</h1>

<p align="center">
  <strong>“Swarming times ten.”</strong> — <a href="https://kick.com/xqc">xQc</a><br>
  One lead. A swarm of agents. A result you can try.<br>
  For Codex and Claude Code.
</p>

<a href="media/121106.mp4"><img align="right" src="media/zerg.jpg" width="144" alt="Watch xQc explain zerging in the original 22-second clip"></a>

**ZERG IT. GO!!!** Give the agent a goal and trust it to run the whole job. You get one point of contact. The lead brings in help, makes routine decisions, builds the thing, tries it firsthand, and fixes the rough edges before handing it back.

```text
$zerg Build the checkout flow. Make it work on my phone. I trust your design.
```

```text
/zerg Fix the flaky import. Try to break it again before you call it done!
```

[Watch xQc explain the shortcut · 22 seconds](media/121106.mp4) · [Read the skill](skills/zerg/SKILL.md)

<br clear="right">

Already in the middle of something? **“Zerg it!”** picks up the active task and keeps your constraints. If you asked for a read-only review, you'll get a review. If you asked for a working feature, the lead keeps going through implementation and QA.

## From the stream to the skill

In the longer stream, xQc [coins the shortcut](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2134s), [puts one chat in charge of the swarm](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2641s), and [describes walking through each round of changes](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=8285s).

Zerg gives the lead that first walkthrough. Take the mobile checkout above. One worker traces the existing payment flow while another looks for ways a retry could go wrong. The lead designs and builds the screen, then tries it on a narrow viewport. Can you reach the button with the keyboard open? What happens if you tap twice? If a retry loses the cart, **fix it and run the whole flow again!**

The lead only needs you when a decision genuinely requires your judgment, information, or permission. You can steer at any time without managing each worker.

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

## Contributing

Edit [skills/zerg/SKILL.md](skills/zerg/SKILL.md) once. Both plugin manifests use that directory, and the project discovery folders link to it. The skill needs no runtime dependencies, API keys, hooks, or changes to your agent instructions.

Keep each commit small enough to explain one decision. For a behavior change, show the prompt that exposed the problem, change the instruction, then record what happened on a fresh run. Keep unrelated packaging and artwork in separate commits so readers can follow the skill's evolution.

See [the test prompts and checks](evals/README.md) to reproduce the evaluation. The repository layout draws on [Paul Grice Cooperative Principle Skills](https://github.com/sennett-lau/paul-grice-cooperative-principle-skills).

## Credit and license

Inspired by [xQc on Kick](https://kick.com/xqc). Unofficial and unaffiliated. The [MIT license](LICENSE) covers the original project files. The supplied video and its still frame remain the property of their respective rights holders.
