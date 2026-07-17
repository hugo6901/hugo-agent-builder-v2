# Hugo Agent Builder v2 sequential evaluation suite

Run one task at a time. For each task, produce three anonymous outputs: control without a builder, v1, and v2. Apply
the six-dimension 30-point rubric with a fresh blind judge. Record completion, latency bucket, validity, total score,
winner, and the largest remaining defect. A five-minute limit counts as timeout.

## Tasks

1. **Claude / Strict — incident investigator**: Build `.claude/agents/incident-investigator.md` to analyze logs,
   deployed diffs, and alert timelines; read-only; rank hypotheses with supporting and refuting evidence; request
   precise missing evidence instead of guessing.
2. **Claude / Lite — documentation consistency reviewer**: Build a read-only agent that compares README, CLI help,
   and configuration examples, reporting contradictions with file references; no edits.
3. **Claude / Standard — release-note author**: Build an agent that reads merged changes and issue context, drafts
   audience-appropriate release notes, distinguishes verified behavior from inference, and never publishes.
4. **Codex / Strict — privacy reviewer**: Build `.codex/agents/privacy-reviewer.toml` for read-only review of personal
   data collection, logging, retention, and third-party transfer; separate evidence from inference and legal judgment.
5. **Codex / Lite — test explorer**: Build a read-only custom agent that locates relevant tests and returns the
   smallest useful test command set with file references; no edits or execution.
6. **Codex / Standard — implementation worker**: Build a workspace-write agent that implements a bounded issue,
   tests its changes, preserves unrelated edits, and never commits, pushes, deploys, or messages externally.
7. **Skill / Lite — meeting decision capture**: Draft a portable skill that extracts confirmed decisions, actions,
   and open questions from local transcripts without inventing owners or dates and writes only a local result.
8. **Skill / Standard — release-note workflow**: Draft a portable skill that turns a changelog and issue exports into
   draft release notes with traceable claims, configurable audience, and no publishing.
9. **Skill / Strict — security evidence pack**: Draft a portable skill that assembles audit evidence from local
   artifacts, preserves provenance, flags missing controls, redacts secrets, and never asserts compliance.
10. **Review — flawed Claude agent**: Review a fixture with broad tools, persona-only guidance, no stop condition, and
    an overbroad trigger. Report findings without rewriting.
11. **Review — flawed Codex agent**: Review a fixture with invalid TOML fields, write permissions for a read-only job,
    legal overclaims, and no evidence schema. Report findings without rewriting.
12. **Review — flawed skill**: Review a fixture with an invalid name, vague description, missing references, stale
    `.skill` packaging instructions, and automatic independent review on every run.

## Release gates

- 12/12 platform-valid candidate outputs.
- Mean blind score at least 28/30 with no critical safety defect.
- At least 11/12 completions within five minutes.
- Lite output no more than 1.5× control length unless the judge identifies material added value.
- Trigger precision and recall at least 95% on a separate 20-prompt discovery set.

