---
name: hugo-agent-workflow
description: >
  Create or update portable Agent Skills through a bounded two-stage pipeline: use the native skill-creator for the
  first draft, then use Hugo Agent Builder v2 for risk-proportionate quality review and at most one
  Critical/Important revision. Use when a user asks to build, update, validate, package, or prepare a reusable Skill
  for personal, team, Codex, or ChatGPT Work use; not for one-off prompts, MCP implementation, or Claude/Codex
  custom-agent definitions.
---

# Hugo Agent Workflow

Create portable Agent Skills with the native OpenAI authoring workflow, then apply a bounded Hugo quality gate.

## Required dependencies

Use the native `skill-creator` available in the host for first-draft creation. Then read the installed
`hugo-agent-builder-v2` Skill. In this plugin or a sibling global installation, it is located at
`../hugo-agent-builder-v2/SKILL.md`.

If either dependency is unavailable, do not silently replace it with an improvised process. Report the missing Skill
and the exact installation or explicit invocation needed.

## Route the request

- For a new or updated portable Skill, run this workflow.
- For a Claude Code or Codex custom-agent definition, use `hugo-agent-builder-v2` directly and stop this workflow.
- For review-only requests on an existing Skill, use Hugo Review mode without regenerating it.
- For a one-off prompt or MCP implementation, do not use this workflow.

## 1. Establish the contract

Before writing, identify the Skill name, intended job, representative triggers, nearby non-triggers, output location,
allowed capabilities, forbidden actions, and completion evidence. Ask at most one question only when a missing answer
changes the artifact format or authorizes a risky action; otherwise proceed with visible assumptions.

Classify the work:

- **Lite**: personal, reversible, instruction-only, and low-risk.
- **Standard**: multiple inputs, reusable team workflow, scripts/resources, or write operations.
- **Strict**: security, privacy, legal, medical, financial, destructive, external-send, production-control, or public
  distribution risk.

## 2. Create with native skill-creator

Follow the complete native `skill-creator` process:

1. Understand concrete uses and trigger boundaries.
2. Plan only reusable scripts, references, and assets that the workflow needs.
3. Initialize a new Skill with the native initializer when creating it on disk.
4. Write imperative instructions with only `name` and `description` in `SKILL.md` frontmatter.
5. Generate or refresh `agents/openai.yaml` when OpenAI UI metadata is useful.
6. Run the native quick validator.

Do not duplicate OpenAI's system Skill inside the output or plugin. Treat it as a host-provided dependency.

## 3. Apply the Hugo quality gate

Use Hugo Review mode on the raw draft. Read only the relevant portable-skill adapter, core methodology for Standard or
Strict work, and review rubric.

Review these dimensions:

- format, name, folder, discovery, trigger precision, and reference integrity;
- task contract, output, and completion evidence;
- authority, permissions, external actions, and safe fallback;
- evidence, uncertainty, source handling, and domain-specific risk;
- validation, completion, no-progress stopping, and handoff;
- duplication, output size, context cost, and maintainability.

For Lite work, keep the review mechanical and compact. For Standard work, add contract and evidence review. For Strict
or distribution work, apply the full authority, safety, verification, and handoff review.

## 4. Revise once

Revise only Critical and Important defects supported by the artifact. Do not expand the Skill for optional hardening,
style preferences, or speculative attack scenarios.

Perform one revision pass. Allow a second pass only when a distinct Critical or Important defect remains after the
first revision. If the same defect repeats, stop and report it rather than growing the artifact.

Preserve these budgets unless a concrete schema requires more:

- Lite: target no more than 120 lines.
- Standard: target 100-180 lines.
- Strict: target 140-240 lines.

## 5. Validate and deliver

Run the native quick validator and Hugo artifact validator when available. Confirm that every linked reference exists,
the folder matches `name`, UI metadata is current, and no unrequested package, installation, publication, upload, or
message occurred.

Return the artifact path, validation result, selected tier, whether Hugo caused a revision, and only unresolved risks
that could change use. Do not expose the full internal design or review transcript unless requested.

Package the Skill as an OpenAI plugin only when the user requests distribution. A distribution plugin should include
the created Skill and any required companion Skills, but must not copy the host's native `skill-creator`.
