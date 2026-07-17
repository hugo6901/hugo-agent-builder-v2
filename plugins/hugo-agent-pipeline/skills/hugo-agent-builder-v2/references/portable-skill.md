# Portable Agent Skill adapter

Use this adapter only when this skill is explicitly asked to draft a skill or when no native skill creator is
available. Otherwise review the native creator's draft.

## Required shape

```markdown
---
name: kebab-case-name
description: What the skill does and when it should be used.
---

# Skill name

<Imperative workflow instructions.>
```

Keep `SKILL.md` focused and below 500 lines. Put task-conditional knowledge in `references/`, deterministic repeated
work in `scripts/`, and files copied into outputs in `assets/`. Every reference must be linked directly from
`SKILL.md` with a clear read condition.

For a Lite portable skill, treat 120 lines as the delivery cap unless a required concrete schema cannot fit. Use one
criteria section, one workflow, and one output template; omit worked examples and final checklists that repeat them.
If the draft exceeds the cap, compress and validate again before delivery.

Do not auto-discover local inputs or choose a semantic scope such as the latest release unless the user explicitly
asks for discovery. When required paths or scope are missing or ambiguous, block the write and report the precise
input needed instead of selecting files or sections on the user's behalf.

## Cross-platform rules

- Use only `name` and `description` in portable frontmatter.
- Keep the folder name equal to `name`.
- Do not depend on host-specific tool names in the portable core; put host differences in adapters.
- Claude Code project discovery uses `.claude/skills/<name>/`.
- Codex repository discovery uses `.agents/skills/<name>/`.
- Claude Chat/Cowork upload uses a ZIP containing the skill folder.
- Codex and ChatGPT Work distribution should use an OpenAI plugin when sharing beyond local authoring.

Create `agents/openai.yaml` only for OpenAI UI policy, presentation, or dependencies. It is optional for the portable
skill core.
