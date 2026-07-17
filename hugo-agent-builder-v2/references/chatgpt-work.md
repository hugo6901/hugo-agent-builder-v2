# ChatGPT Work adapter

ChatGPT Work consumes reusable workflows as skills or plugins. It does not consume Claude Code
`.claude/agents/*.md` or local Codex `.codex/agents/*.toml` as hosted custom-agent definitions.

For a focused reusable workflow, produce a portable skill. For workspace distribution, multiple skills, connectors,
or MCP dependencies, produce an OpenAI plugin with `.codex-plugin/plugin.json` and `skills/<name>/SKILL.md`.

ChatGPT can select skills with `@`; Codex uses `$`. Do not describe a local folder as installed in ChatGPT Work until
it has been created or distributed through the supported product surface.

