# Codex custom agent adapter

Use for project agents at `.codex/agents/<name>.toml` or personal agents at `~/.codex/agents/<name>.toml`.

## Required shape

```toml
name = "agent-name"
description = "What this agent does and when Codex should use it."
sandbox_mode = "read-only"

developer_instructions = """
Define the job, boundaries, workflow, output, and completion here.
"""
```

Required fields are `name`, `description`, and `developer_instructions`. Optional supported Codex configuration may
include `nickname_candidates`, `model`, `model_reasoning_effort`, `sandbox_mode`, `mcp_servers`, and `skills.config`.
Omit optional settings that do not improve the requested agent.

## Permission design

- Use `sandbox_mode = "read-only"` for investigation or review that must not edit.
- Use workspace write only when implementation is the requested job.
- Parent session overrides and approval policy may still govern spawned agents; do not claim stronger isolation than
  the runtime provides.
- External services require explicitly configured tools or MCP servers. Absence of a connector is stronger than a
  prose prohibition.
- When read-only discovery uses repository history, constrain it to the user-supplied range or a small justified
  window; stop on repeated results and report any unsearched range.

Keep `developer_instructions` compact. Prefer a small set of operational rules and an explicit response schema over a
long persona narrative.
