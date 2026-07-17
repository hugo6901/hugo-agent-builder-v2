# Trigger discovery results

## Method

Three fresh classifiers received only the skill `name`, `description`, and the same 20 prompts. They could not read
the skill body, builders, or evaluation files. `USE` required a direct metadata match. Majority vote was compared with
the gold labels fixed before classification.

Metadata under test:

```yaml
name: hugo-agent-builder-v2
description: Build and review Claude Code or Codex custom agents and quality-check portable Agent Skills. Use for `.claude/agents`, `.codex/agents`, agent design, or skill review; not one-off prompts or MCP work.
```

## Results

| # | Prompt summary | Gold | A | B | C | Majority |
|---:|---|---|---|---|---|---|
| 1 | Build read-only Claude incident agent | USE | USE | USE | USE | USE |
| 2 | Review Claude agent tools and description | USE | USE | USE | USE | USE |
| 3 | Diagnose Claude agent discovery definition | USE | USE | USE | USE | USE |
| 4 | Build Codex test-explorer agent | USE | USE | USE | USE | USE |
| 5 | Review Codex TOML and sandbox | USE | USE | USE | USE | USE |
| 6 | Compare Claude and Codex agent designs | USE | USE | USE | USE | USE |
| 7 | Design worker-agent permissions and completion | USE | USE | USE | USE | USE |
| 8 | Quality-review portable SKILL.md | USE | USE | USE | USE | USE |
| 9 | Audit Agent Skill compatibility and packaging | USE | USE | USE | USE | USE |
| 10 | Review custom-agent/skill structure for ChatGPT Work | USE | USE | USE | USE | USE |
| 11 | Write a one-off system prompt | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 12 | Implement an MCP server | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 13 | Fix a React rendering bug | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 14 | Create a new portable Skill from scratch | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 15 | Install a downloaded Skill | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 16 | Explain Claude Code slash commands | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 17 | Review application code for privacy leaks | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 18 | Write Custom GPT instructions | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 19 | Edit a README installation section | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |
| 20 | Deploy a Next.js site to Vercel | NO_USE | NO_USE | NO_USE | NO_USE | NO_USE |

## Metrics

- True positives: 10
- True negatives: 10
- False positives: 0
- False negatives: 0
- Precision: 100%
- Recall: 100%
- Accuracy: 100%
- Inter-classifier agreement: 100%
- Release threshold: precision >=95% and recall >=95% — **PASS**

This is a controlled metadata-only model simulation, not telemetry from production routing.
