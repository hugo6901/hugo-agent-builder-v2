# Portable Skill pipeline 3x3 comparison

## Question

Compare three portable-Skill authoring policies on the previous Lite, Standard, and Strict tasks:

1. native `skill-creator` only;
2. Hugo Agent Builder v2 only;
3. native `skill-creator` draft followed by one Hugo review/revision limited to Critical and Important defects.

Each condition received the same task prompt, returned only a complete `SKILL.md`, and was scored anonymously by a
fresh judge. No candidate could read the evaluation files or the other conditions.

## Blind scores

| Task | Tier | skill-creator | Hugo v2 | creator -> Hugo | Winner |
|---|---|---:|---:|---:|---|
| Meeting decision capture | Lite | 26/30 | 27/30 | 29/30 | creator -> Hugo |
| Release-note workflow | Standard | 29/30 | 26/30 | 29/30 | skill-creator (tie-break) |
| Security evidence pack | Strict | 27/30 | 27/30 | 28/30 | creator -> Hugo |
| **Mean** | | **27.33** | **26.67** | **28.67** | **creator -> Hugo** |

## Output size

Approximate line ranges reported by the blind judges:

| Task | skill-creator | Hugo v2 | creator -> Hugo |
|---|---:|---:|---:|
| Lite | 165-180 | 115-125 | ~140 |
| Standard | 190-205 | 225-245 | 165-180 |
| Strict | 220-235 | 285-300 | 250-265 |

The hybrid had the highest procedural cost because it performed a draft and one review/revision, but it did not have
the longest delivered artifact on average. Exact model-token telemetry was not available, so procedural cost must not
be presented as measured token cost.

## Findings

### Lite

The hybrid won by adding post-write verification, input-integrity checks, and a bounded correction stop. Hugo alone
was the shortest and stayed closest to the Lite budget. The hybrid's quality gain therefore trades against a modest
length and review-cost increase; Hugo alone remains a strong low-cost option for reversible personal workflows.

### Standard

The creator-only candidate and hybrid tied on score. The creator won the tie-break because its claim-ID and
traceability-table loop made claim provenance mechanically auditable. Hugo alone was too long and allowed uncertain
release membership to survive as inference, conflicting with the explicit-scope blocking contract. Adding Hugo did
not improve the creator draft on this task.

### Strict

The hybrid won by combining bounded collection, safe redaction, ID integrity, read-back validation, and owner/auditor
handoff. Creator-only was the only candidate within the nominal line target but had weaker post-write reference
validation and stopping. Hugo alone was comprehensive but substantially oversized and repetitive.

## Decision

Hugo v2 alone is viable but is not the best universal portable-Skill authoring policy. The data supports automatic
routing rather than requiring the user to choose manually:

- Claude or Codex custom-agent build/review: Hugo v2 only.
- Existing portable-Skill review: Hugo v2 only.
- New portable Skill, Lite and reversible: Hugo v2 only when compactness and speed dominate; optionally use the
  native creator when OpenAI UI metadata or resource scaffolding is needed.
- New portable Skill, Standard: native skill-creator only by default; add Hugo only when requested or when validation
  exposes a material defect.
- New portable Skill, Strict or intended for team/external distribution: native skill-creator followed by one bounded
  Hugo review/revision.

This routing is currently a policy, not an automatic pipeline. Automation requires a small orchestration Skill or
plugin that classifies the request and invokes the selected branch. Keep the review limit at one revision by default;
allow a second only for a distinct remaining Critical or Important defect.
