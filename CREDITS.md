# Credits

## AI collaborators

OpenAI Codex (Astra) and Anthropic Claude (Opus) helped build and document this setup under Diego Véliz's direction. This credits the tools used and doesn't imply endorsement by either company.

## pstack

- Author: Lauren Tan, also known as poteto.
- Source: [cursor/plugins, pstack](https://github.com/cursor/plugins/tree/9d3fc719acd04947fcebef97e53e4feac0afe355/pstack).
- Source commit: `9d3fc719acd04947fcebef97e53e4feac0afe355`.
- License: [MIT, copyright 2026 Lauren Tan](LICENSES/pstack.txt).

Active and archived skill folders originate from `pstack/skills/` at the source commit above. They are unchanged except where noted:

- [arena](skills/arena/SKILL.md): simplified to two candidates, catalog-based worker selection, an optional judge, and evidence-based comparison and verification.
- [blast-radius](skills/blast-radius/SKILL.md): made history review and evidence rules self-contained and aligned optional alternative reviews with arena.
- [bro](archive/bro/SKILL.md)
- [how](skills/how/SKILL.md): adapted agent setup blocks for portable delegation, task-specific models and effort, disabled fast mode, updated reference prompts for direct investigation and available tools, and removed the referral to the omitted rationale-investigation skill. Explorers now report supporting files only.
- [principle-attack-the-premise](skills/principle-attack-the-premise/SKILL.md) with links adjusted to archived references.
- [principle-build-the-lever](archive/principle-build-the-lever/SKILL.md)
- [principle-encode-lessons-in-structure](archive/principle-encode-lessons-in-structure/SKILL.md)
- [principle-exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md)
- [principle-experience-first](archive/principle-experience-first/SKILL.md)
- [principle-fix-root-causes](archive/principle-fix-root-causes/SKILL.md)
- [principle-guard-the-context-window](archive/principle-guard-the-context-window/SKILL.md)
- [principle-laziness-protocol](archive/principle-laziness-protocol/SKILL.md). Replaced the fixed depth limit with maintainability guidance and explicit verification.
- [principle-prove-it-works](archive/principle-prove-it-works/SKILL.md)
- [principle-redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md)
- [principle-separate-before-serializing-shared-state](archive/principle-separate-before-serializing-shared-state/SKILL.md)
- [teach](skills/teach/SKILL.md): replaced mandatory helper invocations with direct, scoped investigation and explicit evidence rules.
- [technical-writing](skills/technical-writing/SKILL.md). Relaxed heading rules and made the additional prose review optional.
- [unslop](skills/unslop/SKILL.md)

## tstack

- Author: Theo Browne, also known as t3dotgg.
- Source: [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414).
- Source commit: `b4260d887cf22bd26617cdf86847138577d46414`.
- License: [MIT, copyright 2026 Theo Browne](LICENSES/tstack.txt).

The following skill folders originate from `skills/` at the source commit above:

- [council](skills/council/SKILL.md): adapted for two providers, with Opus and Astra as scoring judges and Sol as a non-scoring investigator. Added per-role effort, a findings format and round limit based on sol-loop, and a stopping rule based on verified bugs.
- [sol-loop](skills/sol-loop/SKILL.md): capped Sol's reasoning effort at `high`.

## Uizze

[ui-taste](skills/ui-taste/SKILL.md) comes from Uizze's [hosted skill index](https://uizze.sh/.well-known/agent-skills/index.json). This copy uses the `uizze-design-v14` release (skill version `0.3.0`).

The package includes its [Apache 2.0 license](skills/ui-taste/LICENSE), [third-party notices](skills/ui-taste/NOTICE), and [source manifest](skills/ui-taste/MANIFEST.json).

[anti-ui-slop](archive/anti-ui-slop/SKILL.md) comes from the [Uizze GitHub repository](https://github.com/uizze/uizze/tree/fc401e9e654cbafe427b0c98142fc8bccd0c4e7e/skills/anti-ui-slop). The copy includes its license and notices.

## Other design skills

- [thinkui](skills/thinkui/SKILL.md) comes from the [ThinkUI repository](https://github.com/Dionisselami/thinkui/tree/b94cbdfbdd30b872288116e4c2c68a4ed0b70e56/skills/thinkui). The skill declares an MIT license and uses a hosted MCP service.
- [design-taste-frontend](archive/design-taste-frontend/SKILL.md) comes from [Leon Lin's Taste Skill repository](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill). The copy includes the repository's MIT license and the original asset credits. Local changes allow brand-specific colours and independent checks after a gate error.
- [emil-design-eng](skills/emil-design-eng/SKILL.md) comes from [Emil Kowalski's skills repository](https://github.com/emilkowalski/skills/tree/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/emil-design-eng). The copy includes the repository's license. Local changes skip the introductory pause for actionable requests and allow authorized video review.
- [web-design-guidelines](skills/web-design-guidelines/SKILL.md) comes from [Vercel's agent skills repository](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines). The copy includes the MIT license from the bundled [guidelines source](https://github.com/vercel-labs/web-interface-guidelines/tree/434b7f91364665f2f733b310ec54809bf8f37937). Local changes infer review scope from the request and changed files.

- [cinematic-scroll](skills/cinematic-scroll/SKILL.md) identifies [MustBeSimo's repository](https://github.com/MustBeSimo/cinematic-scroll-skill) as its homepage and declares version 2.7.6. Local invocation settings require explicit selection in Codex and Claude.
- [libraries-dev](archive/libraries-dev/SKILL.md) and [scroll-craft](archive/scroll-craft/SKILL.md) were moved intact from the previous collection. Their upstream revisions are unverified.
