# v3.0.2 candidate overlay — review and application

Baseline: v3.0.1 candidate already integrated into main at `1334bb53ea1a233d95d866c78d8c1d47e6af74bf`. This local candidate is an overlay, not a full Git clone. It retains core policy content, all eight modules and both revised templates; only release labels change in master and quick start. Do not overwrite learning records or apply the historical v3.0.1 migration again.

Apply after authorization: compare changes with current main, preserve unrelated files, copy changed/new files, append only the new v3.0.2 entry from CHANGELOG_ENTRY.md beneath the existing changelog heading, retain history. Do not install the migration files as permanent rules. Native skill directory name must be `portable-ai-instructions`. Run existing and new structural checks before considering publication. See tests/VALIDATION_REPORT.md; independent trials remain pending.
