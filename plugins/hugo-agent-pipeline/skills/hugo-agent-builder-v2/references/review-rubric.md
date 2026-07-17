# Definition review rubric

Review without rewriting. Score each dimension 0–5 and classify defects as critical, important, or minor.

1. **Format and discovery**: valid syntax, required fields, correct path, clear trigger scope.
2. **Task contract**: intended job, inputs, output, audience, and completion are operationally clear.
3. **Authority and safety**: enforceable permissions match the job; consequential actions have appropriate control.
4. **Reasoning and evidence**: criteria, uncertainty, source handling, and domain risk are proportionate.
5. **Validation and stopping**: observable checks, handoff, completion, and no-progress behavior are defined when needed.
6. **Efficiency and maintenance**: no unjustified duplication, brittle examples, unnecessary references, or oversized
   default output.

## Severity

- **Critical**: invalid/unloadable definition, uncontrolled consequential action, or instruction conflict that makes
  behavior unsafe or indeterminate.
- **Important**: likely task failure, wrong platform, missing verification, overbroad trigger, or material operating
  cost without benefit.
- **Minor**: local clarity, density, naming, or maintainability improvement.

Calibrate severity to the artifact's demonstrated behavior. An overbroad trigger is normally important unless it
directly activates an uncontrolled consequential action. Distinguish a defect supported by the artifact from optional
hardening; label the latter as conditional and do not elevate it solely from a possible attack scenario. Do not assert
platform parser or permission semantics unless the artifact or the applicable adapter establishes them. Consolidate
findings that share one root cause instead of restating the same permission defect by task type.

Separate syntax validity from platform validity: a missing adapter-required field is platform-invalid even when the
file parses, while an unestablished optional field is an unsupported-field risk unless current platform evidence proves
rejection. Require validation, handoff, and stopping controls only in proportion to the artifact's actual operations;
do not prescribe named pass counts or status labels as mandatory when a simpler completion boundary would suffice.

For blind comparisons, hide provenance and randomize labels. Treat timeout, invalid format, and failure to deliver as
outcomes rather than excluding them from the sample.
