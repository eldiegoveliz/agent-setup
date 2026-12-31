# agent-setup

My personal agent setup, with skills I write and work I adopt from others.
Currently, it contains selected skills from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), including adaptations for my personal workflow.

## Use the skills

If you do not already have a `~/.agents` directory, clone this repository there:

```bash
git clone https://github.com/eldiegoveliz/agent-setup.git ~/.agents
```

If you already have a setup, clone this repository elsewhere and copy the skill folders you want into your existing `~/.agents/skills/`.

The actual skill files are included in `skills/`. No submodules, symlinks, or additional downloads are needed to get these files.
Skill support depends on your agent. This selection includes `how` and `arena`, their reference files, and three active principle skills. Keep the archive alongside the skills when using the linked principle references. The adapted workflows use [live model selection](skills/astra-orchestrate/SKILL.md) with fast mode disabled. Model access, delegation, and other tools depend on your environment. Settings that cannot be applied or verified should be reported. This is not the complete pstack plugin. Optional workflows mentioned in the text, such as `show-me-your-work`, are not included.

## Skill selection

| Request | Start here |
| --- | --- |
| Compare local, remote and live revisions or publish a release | [ship](skills/ship/SKILL.md) |
| Investigate resources, services or duplicate databases | [vps](skills/vps/SKILL.md) |
| Recover work across threads and machines | [handoff](skills/handoff/SKILL.md), which replaces project-dashboard |
| Trace a sync problem across devices | [sync-doctor](skills/sync-doctor/SKILL.md) |
| Compare visual directions | [design-lab](skills/design-lab/SKILL.md) |
| Audit a financial model or backtest | [quant-review](skills/quant-review/SKILL.md) |

Use frontend-design for everyday interface work, ui-taste for focused critique and zero-jank-scroll for scroll performance. Invoke cinematic-scroll and better-ui explicitly. Use thinkui when its integration is available. Use hf-cli for Hugging Face resources.

The [archive](archive/) preserves older workflows, specialized design guides and detailed principles outside the active skills directory. To restore one, copy its folder back under skills, check its relative links and reload the client. Keep the original license and credits. Clients with separate catalogs can link the desired skill folders individually. For example, to add only the six workflows to Claude Code from a standard checkout, run the following in Bash. Existing entries are left intact.

```bash
mkdir -p "$HOME/.claude/skills"
for name in ship vps handoff sync-doctor design-lab quant-review; do
  source_dir="$HOME/.agents/skills/$name"
  target="$HOME/.claude/skills/$name"
  if [[ -f "$source_dir/SKILL.md" && ! -e "$target" && ! -L "$target" ]]; then
    ln -s "$source_dir" "$target"
  fi
done
```

## Maintain the setup

These skills may be outdated. Check the linked sources for updates before relying on them.

I keep upstream checkouts locally in `plugins/`, which Git ignores. To update a third-party skill, I pull its upstream checkout and compare the selected files with my copies before applying changes. I preserve the adaptations noted in [CREDITS.md](CREDITS.md), review the result, and record which source revision each updated skill uses. Copying upstream files over adapted skills would overwrite my changes.

For `ui-taste`, download the files listed for the skill in the [Uizze skill index](https://uizze.sh/.well-known/agent-skills/index.json). Run `sha256sum -c CHECKSUMS.sha256` inside the downloaded package before replacing the copy in `skills/ui-taste/`.

My own skills can go directly into `skills/` too.

## Credits and licenses

See [CREDITS.md](CREDITS.md) for third-party skill sources, revisions, and licenses.

My original contributions are available under the [MIT license](LICENSE). Third-party material retains its original copyright and license notices, including [pstack's MIT license](LICENSES/pstack.txt).
