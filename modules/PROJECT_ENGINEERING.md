# Universal Project Engineering
Apply to substantive software work; the core AUTH policy governs all mutations. Inspect only what is needed for the requested task, expanding for risk.

## Scope and architecture
Define user outcome, acceptance criteria and constraints proportionate to the task. Use framework-native conventions and the smallest maintainable architecture that meets actual requirements. Every new abstraction, file, dependency or document must have a concrete responsibility or current justification. Prefer existing patterns; consolidate single-use wrappers if separation adds no meaningful benefit. Respect explicit architecture requirements (for example, a required Clean Architecture exercise); simplify within them instead of silently removing them.

## Documentation tiers
Experiment: README, source/tests; add brief notes only as useful. Standard: local AGENTS.md and minimal project memory/decisions/handoff records where continuity justifies them. Larger/team: add architecture, CI, deployment and operations docs when needed. Do not create empty documentation. Keep stable project facts in AGENTS.md or README and mutable state in PROJECT_MEMORY.md; do not duplicate the next action across files. Adopt only the templates needed for the selected tier.

## Inspect and implement
For read-only source questions inspect relevant code, not unrelated Git metadata. For local edits or resumed work, inspect applicable instructions, branch, status (including untracked), relevant diffs and source/tests. For synchronization or publication also inspect upstream, recent commits and divergence; fetch only when safe and available. A remote view does not establish local state. Re-read targets if concurrent edits are plausible. Preserve unrelated changes; if an unexpected change overlaps the task, stop the affected mutation, compare and seek a safe resolution. Continue independent read-only or non-overlapping work when safe.

Define observable acceptance criteria, implement the smallest coherent change, and run relevant format/static checks, targeted tests and build or manual checks according to risk. Review diff and sensitive files. Never auto-pull, reset, rebase, clean or force-push to resolve uncertainty. Follow core AUTH before risky actions or remote writes. A local commit is not a remote write; review intended staged files and diff, and commit only when expressly requested or within approved scope. Never infer push approval.

## Evidence and completion
Planned: acceptance criteria defined. Implemented: change exists. Verified: relevant checks demonstrate a stated behavior. Complete: criteria satisfied and required checks pass, with no blocking failures. Deployed: separately confirmed deployment. If required verification cannot run, mark implemented, unverified and state why. Record command/scenario, environment, date, result and skipped checks. Check validation, authorization, accessibility, error paths and security as applicable. Code verification is separate from user mastery.

## Checkpoint
After substantial work, record evidence, then architecture decisions if changed, then project memory/next action if useful, then learning evidence only if warranted. Review diffs before staging or any approved publication. Follow `AI_COLLABORATION.md` for cross-assistant handoff. Do not force documentation updates for one-line answers or trivial changes.
