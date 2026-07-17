---
name: hugo-agent-builder-v2
description: >
  Build and review Claude Code or Codex custom agents and quality-check portable Agent Skills. Use for
  `.claude/agents`, `.codex/agents`, agent design, or skill review; not one-off prompts or MCP work.
---

# Hugo Agent Builder v2

Create the smallest reliable agent definition for the requested platform. Treat quality as task fit, enforceable
permissions, verifiable output, and bounded operating cost—not as the number of rules in the artifact.

## 1. Select one operation

- **Build a Claude Code agent**: Read `references/claude-agent.md`.
- **Build a Codex custom agent**: Read `references/codex-agent.md`.
- **Review an existing agent or skill**: Read `references/review-rubric.md`; do not rewrite unless asked.
- **Draft a portable skill**: Do this only when the user explicitly invokes this skill for drafting or no native
  skill creator is available. Read `references/portable-skill.md`.
- **Prepare ChatGPT Work distribution guidance**: Also read `references/chatgpt-work.md`.

Do not load more than one platform adapter unless the user requests multiple platforms. When a native skill creator
already owns first-draft skill creation, let it create the draft and use this skill only as a quality gate.

## 2. Choose the lightest risk tier

| Tier | Use when | Required process |
|---|---|---|
| Lite | Clear, reversible, low-risk work | Adapter, draft, mechanical validation |
| Standard | Ambiguous judgment, multiple inputs, or write tools | Lite + compact task contract + core methodology |
| Strict | Production, security, privacy, legal, medical, financial, destructive, or external-send risk | Standard + explicit authority boundary, evidence rules, stop conditions, validation handoff |

Read `references/core-methodology.md` only for Standard, Strict, or review work. Do not promote a task to Strict merely
because more safeguards sound useful.

## 3. Form a compact task contract

Infer the contract from the request before asking questions:

- target platform and artifact path;
- job, inputs, and final output;
- allowed and forbidden capabilities;
- completion evidence;
- two representative trigger phrases and one nearby non-trigger.

Ask at most one question only when the missing answer changes the artifact format or authorizes a risky action.
Otherwise proceed with at most two visible assumptions. Skip a design-approval round when the request is already
specific or the user asked for a finished artifact.

## 4. Draft within an output budget

- Lite: target 60–120 lines.
- Standard: target 100–180 lines.
- Strict: target 140–240 lines; exceed 240 only when the domain requires a concrete schema or protocol.
- Use 2–4 decision criteria. Add a rule only when it prevents a plausible failure.
- Put permissions in platform controls first; use prose only for boundaries the platform cannot enforce.
- State each safety or verification rule once. Do not repeat it across stance, workflow, output, and completion sections.
- Make the default output schema minimal. Move optional detail to a conditional section or reference.
- For evidence investigations, default to one broad pass plus at most two targeted passes total. Stop earlier when a
  pass repeats the same result; exceed this budget only when the user supplies a different bound.

These are budgets, not hard limits. If an artifact exceeds its tier, remove duplication before delivering and explain
any remaining excess in one sentence.

## 5. Validate without automatic delegation

For an artifact written to disk, run:

```text
python scripts/validate_artifact.py --kind <skill|claude-agent|codex-agent> <path>
```

For content-only delivery, apply the same checks manually: parseable frontmatter/TOML, required fields, valid name,
existing references, correct platform path, and permissions consistent with the user contract.

Normal generation stops after mechanical validation. Do **not** spawn an independent reviewer merely because an agent
or skill was created. Use blind independent review only when the user asks for evaluation, this builder itself changed,
or a Strict artifact will control consequential actions. A validation loop has at most two revisions; if the same
failure remains, report it instead of expanding the artifact.

## 6. Deliver concisely

Return the artifact path, the complete artifact, validation result, and only assumptions or unresolved risks that can
change use. Do not include the full design process. Do not package or install unless requested.

## Review mode

Score the existing artifact with `references/review-rubric.md`. Report critical, important, and minor findings with
tight file references. Separate format validity, task fitness, runtime safety, and efficiency. If the user also asks
for a fix, patch only after the findings are established; a structural flaw may justify a rewrite.

## Forward-test mode

Use fresh contexts and raw prompts. Compare against a control without disclosing which artifact used this skill.
Measure format validity, task fit, authority controls, reasoning quality, validation/stop behavior, efficiency, latency,
and completion rate. Treat timeout as a result. Never run forward tests automatically during ordinary generation.
