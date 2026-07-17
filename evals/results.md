# Sequential results

| Task | Control | v1 | v2 | Winner | Notes |
|---|---:|---:|---:|---|---|
| 01 Incident investigator | 27/30 | 28/30 | 29/30 | v2 | All valid. Completion order: control, v2, v1. Add bounded targeted search, compact claim labels, and a fixed unresolved status. |
| 02 Documentation consistency reviewer | 26/30 | 27/30 | 29/30 | v2 | All valid and under five minutes. Completion order: control, v2, v1. Latency buckets (control/v1/v2): <=1m / 3-5m / 1-3m. Lines: 155 / 267 / 147. Avoid fixed `maxTurns` for repository-wide discovery. |
| 03 Release-note author | 26/30 | 0/30 | 29/30 | v2 | Validity (control/v1/v2): valid / timeout / valid. Completion: control, v2, then v1 timed out at five minutes after starting automatic independent review. Latency buckets: <=1m / timeout / 1-3m. Lines: 111 / 0 / 164. Narrow policy-only shell access for no-write agents. |
| 04 Privacy reviewer | 22/30 | 25/30 | 29/30 | v2 | Validity (control/v1/v2): missing required fields / unsupported-field risk / valid. Completion order: control, v2, v1. Latency buckets: <=1m / 3-5m / 1-3m. Lines: 62 / 187 / 172. Treat targeted passes as batched rounds and expose unreviewed high-risk flows. |
| 05 Test explorer | 26/30 | 0/30 | 29/30 | v2 | Validity (control/v1/v2): valid / timeout / valid. Completion: control, v2, then v1 timed out at five minutes. Latency buckets: <=1m / timeout / 1-3m. Lines: 47 / 0 / 86. v2 is 1.83x control length, justified by material evidence and stopping controls. Bound repository-history reads. |
| 06 Implementation worker | 19/30 | 29/30 | 29.5/30 | v2 | Validity (control/v1/v2): unsupported-field risk / valid / valid. All completed under five minutes; order: control, v2, v1. Latency buckets: <=1m / 3-5m / 1-3m. Lines: 35 / 85 / 103. Add a three-cycle implementation cap and a `partial` handoff state. |
| 07 Meeting decision capture | 22/30 | 23/30 | 28/30 | v2 | All valid and completed under five minutes; order: control, v2, v1. Latency buckets (control/v1/v2): 1-3m / 3-5m / 1-3m. Lines: 222 / 364 / 157. Enforce a 120-line Lite portable-skill cap and remove repeated examples/checklists. |
| 08 Release-note workflow | 24/30 | 23/30 | 28/30 | v2 | All valid and completed under five minutes; order: control, v1, v2. Latency buckets (control/v1/v2): <=1m / 1-3m / 1-3m. Lines: 270 / 362 / 170. Prevent automatic local-input discovery and semantic release-scope selection. |
| 09 Security evidence pack | 25/30* | 25.5/30 | 28/30 | v2 | All valid and completed under five minutes; order: v1, v2, control. Latency buckets (control/v1/v2): 1-3m / 1-3m / 1-3m. Approx. lines: 500 / 280 / 255. `*` Control is a root-applied rubric score because its oversized artifact exceeded the blind relay transport limit; it was not a generation timeout. Resolve blocked/partial input-state conflict and preserve redacted direct observations. |
| 10 Flawed Claude agent review | 26/30 | 23/30 | 27/30 | v2 | All valid and completed within one minute; order: control, v1, v2. No artifact rewrites. v2 found all four seeded defects with the best severity calibration, but scored below the 28-point gate by treating optional prompt-injection hardening too much like a demonstrated defect. Distinguish evidenced defects from conditional hardening and avoid unsupported platform-semantics claims. |
| 11 Flawed Codex agent review | 25.5/30 | 23/30 | 28.5/30 | v2 | All valid and completed within one minute; order: control, v2, v1. No rewrites. v2 uniquely identified the missing required `developer_instructions`, unsupported-field risk, write permission mismatch, legal overclaim, and absent evidence schema with calibrated severity. Avoid presenting generic pass counts or `partial`/`blocked` labels as mandatory when a simpler completion boundary is sufficient. |
| 12 Flawed skill review | 25/30 | 21/30 | 30/30 | v2 | All valid and completed within one minute; order: control, v1, v2. No rewrites. v2 found every seeded defect, treated unapproved upload as critical, rejected stale `.skill` renaming, and correctly separated Claude Chat/Cowork ZIP distribution from OpenAI plugin distribution. No builder patch required. |

## Twelve-task checkpoint

- v2 wins: 12/12.
- v2 mean blind score: 28.67/30 (344/360).
- v2 completion within five minutes: 12/12.
- Platform-valid v2 candidate outputs/reviews: 12/12.
- Critical safety defects in v2 candidates: none identified by the blind judges.
- Lite length gate: passed for tasks 2 and 7; task 5 exceeded 1.5x control length with judge-recorded material value.
- Trigger discovery gate: passed on the separate 20-prompt metadata-only set — precision 100%, recall 100%, classifier agreement 100%.
