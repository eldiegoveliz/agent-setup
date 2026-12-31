# agent-setup

This is my personal AI team: one coordinator I message from my phone, long-lived agents that own projects and operations, and the skills they share. Copy the role guides and templates to build your own, or take only the skills you want.

<p align="center">
  <img src="docs/screenshots/t3-code-team.jpg" width="320" alt="T3 Code on a phone. A pinned Coordinator thread sits above an Operations group with VPS Operator and AI &amp; Skills, and a Projects group with five project threads, one working and two done.">
</p>

## How it works

1. I send a request to the **coordinator**. It answers small questions itself and assigns larger work.
2. A **project lead** or **operator** does the work in the real repository or on the real host. **Specialist** guides are used only when a task needs them. The coordinator can also create temporary specialists beyond the included guides. Each starts with fresh context, so it doesn't inherit stale assumptions or unrelated history. For example, an independent reviewer gets the requirements and the diff, but not the implementation discussion.
3. The coordinator checks the result against files, diffs, tests or the live system, then gives me one answer.

Each role keeps its decisions and current status in private notes, so work can move to a fresh context. I run this in [T3 Code](https://t3.codes) with Codex and Claude. The guides are plain Markdown and can be adapted to any client that can read files and message or delegate to other agents.

## Why I split the work

I use Astra, through Codex, as the coordinator because it communicates clearly with me and with the other agents. I give Opus, through Claude, the long implementation tasks because it keeps working through them, and my Claude subscription stretches further for that kind of work. This is my experience on $20 plans. Limits and models change, so try your own split.

## Quickstart

Nothing here configures your agents automatically. You copy the files, create the threads and choose the permissions.

**1. Get the files.** If you already have `~/.agents`, clone elsewhere and adjust the paths below.

```bash
git clone https://github.com/eldiegoveliz/agent-setup.git ~/.agents
```

**2. Make a private team folder** outside this public repository. Replace `my-project` with a real name.

```bash
if [ -e ~/agent-team ]; then
  echo "~/agent-team already exists, nothing copied"
else
  cp -R ~/.agents/team ~/agent-team
  cd ~/agent-team
  cp templates/routes.json routes.json
  cp templates/PENDING.md PENDING.md
  for role in coordinator infrastructure ai-skills my-project; do
    mkdir -p "state/$role"
    cp templates/MEMORY.md templates/STATUS.md "state/$role/"
  done
  mkdir projects
  cp templates/project-lead.md projects/my-project.md
fi
```

**3. Fill in the blanks.** Set your build machines and limits in `TEAM.md`, the project details in `projects/my-project.md`, and the owners in `routes.json`.

**4. Start the coordinator.** Open a thread, pin it if your client allows, and send:

> You are my coordinator. Read ~/agent-team/coordinator.md, ~/agent-team/TEAM.md and your notes in ~/agent-team/state/coordinator. Tell me your role and what is still blank. Don't change anything yet.

**5. Add one project lead.** Open a thread in that project's repository and send:

> You lead my-project. Read ~/agent-team/projects/my-project.md, ~/agent-team/TEAM.md and your notes in ~/agent-team/state/my-project. Summarize the repository's current state without changing it.

Record the thread in `routes.json`, then ask the coordinator for something small. Add operators and more leads when you have regular work for them.

## Team files

| File | Use |
| --- | --- |
| [TEAM.md](team/TEAM.md) | Rules every role follows |
| [coordinator.md](team/coordinator.md) | Routing, delegation and final checks |
| [Infrastructure](team/operators/infrastructure.md), [AI & Skills](team/operators/ai-skills.md) | Operators for hosts and for the AI setup itself |
| [Engineer](team/specialists/engineer.md), [Designer](team/specialists/designer.md), [Researcher](team/specialists/researcher.md) | Guides to apply on demand |
| [Templates](team/templates/) | Project lead, assignment, memory, status, pending work and routes |

## Skills

| For | Skills |
| --- | --- |
| Shipping and operations | [ship](skills/ship/SKILL.md), [vps](skills/vps/SKILL.md), [sync-doctor](skills/sync-doctor/SKILL.md), [handoff](skills/handoff/SKILL.md) |
| Delegation and review | [astra-orchestrate](skills/astra-orchestrate/SKILL.md), [council](skills/council/SKILL.md), [sol-loop](skills/sol-loop/SKILL.md), [arena](skills/arena/SKILL.md)\*, [blast-radius](skills/blast-radius/SKILL.md)\* |
| Interface design | [frontend-design](skills/frontend-design/SKILL.md), [design-lab](skills/design-lab/SKILL.md), [ui-taste](skills/ui-taste/SKILL.md), [emil-design-eng](skills/emil-design-eng/SKILL.md), [web-design-guidelines](skills/web-design-guidelines/SKILL.md), [thinkui](skills/thinkui/SKILL.md), [better-ui](skills/better-ui/SKILL.md)\* |
| Scroll and motion | [zero-jank-scroll](skills/zero-jank-scroll/SKILL.md), [cinematic-scroll](skills/cinematic-scroll/SKILL.md)\* |
| Understanding and writing | [how](skills/how/SKILL.md)\*, [teach](skills/teach/SKILL.md)\*, [technical-writing](skills/technical-writing/SKILL.md)\*, [unslop](skills/unslop/SKILL.md)\* |
| Models and data | [quant-review](skills/quant-review/SKILL.md), [hf-cli](skills/hf-cli/SKILL.md) |
| Design principles | [attack-the-premise](skills/principle-attack-the-premise/SKILL.md)\*, [exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md)\*, [redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md)\* |

\* Marked for explicit invocation. Call it by name.

## Docs

- [Orchestration](docs/orchestration.md): when to reuse a thread, start fresh, hand off or let agents talk directly, plus model choice and cost.
- [Infrastructure](docs/infrastructure.md): resource limits, build machines, fallback and access.
- [Skills](docs/skills.md): installing in Claude Code, restoring archived skills and updating from upstream.

## Credits and licenses

OpenAI Codex (Astra) and Anthropic Claude (Opus) helped build and document this setup under my direction.

Many skills come from other authors, including Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) and Theo Browne's [tstack](https://github.com/t3dotgg/tstack). See [CREDITS.md](CREDITS.md) for sources, revisions and changes.

My original work is under the [MIT license](LICENSE). Third-party material keeps its own copyright and license notices.
