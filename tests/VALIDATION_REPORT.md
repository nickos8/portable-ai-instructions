# v3.0.2 local validation report — 2026-12-02

Status: structurally verified candidate, behavioral and native-client validation pending. No GitHub mutations performed. The baseline is the local v3.0.1 overlay previously integrated into main at 1334bb53ea1a233d95d866c78d8c1d47e6af74bf. This candidate is an overlay, not a full clone; inherited files remain in the target repo.

## Initial proposal
The original SKILL.md passed 8/12 new static checks. Four design requirements were absent: truthful version confirmation instead of a hardcoded example; same-revision reference loading and mismatch handling; explicit distinction between URL activation and native installation; reuse in the same session without unnecessary reloads. These are policy/format tests, not observed failures of a running AI.

## Revised candidate: executed checks
| Test | Result |
|---|---|
| Existing structural contract | 12/12 passed |
| Existing seeded textual regressions | 10/10 detected |
| Evaluator unit tests (synthetic scoring fixtures only) | 5/5 passed |
| Skill format and activation contract | 12/12 passed |
| New skill mutation tests | Initially 8/9, then 9/9 detected after tightening the missing-core assertion |

Total final checks: 48/48 (29 unit/structural assertions/tests and 19 deliberately seeded faults). This is not a probability of compliance. The mutation tests use known textual faults and do not detect arbitrary contradictory paraphrases.

Verified preservation: all eight modules and both revised templates are byte-identical to baseline; master and quick start differ only in version labels. Feynman, adaptive modes, privacy, authorization and mastery rules are retained. README, changelog entry, version-dependent tests, and candidate audit were updated. Existing Git history, security checklist, learning records and inherited templates are not overwritten by the overlay. The old v3.0.1 policy-migration note is omitted from this new overlay because the migration has already been integrated.

## Design compatibility
Local checks cover YAML frontmatter, required name/description constraints, matching directory name, string metadata version, reference existence for core and quick start, and relevant module names. Reviewed Agent Skills specification (https://agentskills.io/specification) and OpenCode discovery documentation (https://opencode.ai/docs/skills). This is a documentation-based compatibility check, not execution of the official reference validator or a client installation. Local new skill checks require PyYAML; normal use does not require Python or PyYAML.

## Remaining gates
- 12 new activation fixtures prepared in SKILL_ACTIVATION_SCENARIOS.md; 0 independent activation trials run.
- Existing 24 behavioral cases and scoring harness retained for v3.0.1 vs v3.0.2; no new independent trials run.
- OpenCode, Codex and Claude executable commands were not available in this test environment. Real native discovery, URL retrieval and instruction adherence were not tested on these clients.
- The final merged repository must include inherited files and preserve historical changelog. Re-run checks on the assembled tree before release.

Recommendation: safe to review on a separate branch; do not describe it as a fully validated cross-assistant release. Use real independent sessions and check actual tool activity before declaring native compatibility or one-sentence activation reliable.
