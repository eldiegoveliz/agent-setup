# Using and maintaining the skills

Each folder in [`skills/`](../skills/) is self-contained apart from a few links to [`archive/`](../archive/), so keep both if you use the principle skills. To take only some skills, copy their folders into your own skills directory.

Support depends on your client. Model access, delegation, MCP servers and command-line tools must already be available. `thinkui` needs its hosted MCP service, and `hf-cli` needs the Hugging Face `hf` command. This is a selection from pstack, not the complete plugin, so workflows mentioned in passing, such as `show-me-your-work`, may not be included.

## Claude Code

Claude Code reads personal skills from `~/.claude/skills`. This links six workflows from a checkout at `~/.agents` and leaves existing entries alone. Edit the list to suit you.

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

## Archive

The archive holds older workflows, specialized design guides and detailed principles that no longer need to be active. To restore one, copy its folder to `skills/`, check its relative links and reload the client. Keep its license and credits.

## Updating from upstream

Copies here can fall behind their sources. I keep upstream checkouts in `plugins/`, which Git ignores.

1. Update the upstream checkout.
2. Compare the selected files with the copies here. Don't copy over adapted skills: the changes listed in [CREDITS.md](../CREDITS.md) would be lost.
3. Review the result and record the new source revision in `CREDITS.md`.

For `ui-taste`, download the files listed in the [Uizze skill index](https://uizze.sh/.well-known/agent-skills/index.json) and run `sha256sum -c CHECKSUMS.sha256` in the downloaded package before replacing the copy.
