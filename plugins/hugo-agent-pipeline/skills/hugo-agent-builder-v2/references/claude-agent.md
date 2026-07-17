# Claude Code custom agent adapter

Use for project agents at `.claude/agents/<name>.md` or user agents at `~/.claude/agents/<name>.md`.

## Required shape

```markdown
---
name: kebab-case-name
description: What the agent does and when Claude should delegate to it.
tools: Read, Glob, Grep
permissionMode: plan
---

# Job

<Instructions that define scope, workflow, output, and completion.>
```

Only `name` and `description` are universally required. Add `tools`, `disallowedTools`, `model`, `permissionMode`,
`skills`, `maxTurns`, `mcpServers`, or other supported fields only when the task needs them.

Set `maxTurns` only when the work scope is predictably bounded. For repository-wide discovery or review, prefer an
explicit no-progress stop condition and omit a fixed turn cap unless incomplete coverage is guaranteed to be reported.

## Permission design

- Read-only analysis: prefer a read-only tool allowlist and `permissionMode: plan`.
- When repository provenance requires shell access, name the smallest read-only command families, prefer
  `git --no-optional-locks --no-pager`, forbid redirection and stateful helpers, and state when the boundary is
  policy-enforced rather than command-enforced.
- Editing: grant only the tools needed for the requested files; keep deployment or external-send tools absent.
- Plugin-shipped agents have additional restrictions on permission-related fields; use the plugin adapter or current
  platform documentation when packaging as a plugin.

Do not list invented tool names. Do not use prose as the only control for destructive or external actions when the
tool surface can exclude them.

## Content selection

Lite agents usually need: job, boundaries, workflow, output. Standard and Strict agents may add decision criteria,
evidence handling, stop conditions, and validation handoff. Avoid separate sections that restate identical limits.
