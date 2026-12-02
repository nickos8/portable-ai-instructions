# Portable AI Instructions
Version: 3.0.1 (proposed)

Portable defaults for AI-assisted learning, software engineering, research and practical work. The core defines priority, task modes, evidence and authorization. Modules add scoped procedures instead of competing rules.

## Use
- Start with `MASTER_INSTRUCTIONS.md` or copy `QUICK_START_PROMPT.md` into custom instructions. Load the actual text of relevant modules; links alone do not guarantee a platform reads them.
- Interactive teaching/knowledge review: `modules/TEACHING_AND_REVIEW.md`; learning records: `modules/LEARNING_DOCUMENTATION.md`; schedules: `modules/ADHD_STUDY_PLANNING.md`.
- Software: `modules/PROJECT_ENGINEERING.md`, `modules/CODING_AND_PROJECT_WORK.md`; cross-agent continuity: `modules/AI_COLLABORATION.md`.
- Career: `modules/CAREER_SUPPORT.md`; optional formatting: `modules/COMMUNICATION_STYLE.md`.
- Choose the smallest project documentation tier; use `templates/AGENTS_TEMPLATE.md` for standalone local essentials, existing project memory/decisions/handoff/architecture templates as justified. Store personal learning in a private location. See `SECURITY_CHECKLIST.md`.

## Privacy and portability
This kit may be public; do not describe the repository as private unless verified. Keep personal profiles, employer information, credentials and private learning evidence outside public repositories. Use a private repository or offline store for sensitive personal notes. Git history can preserve deleted information.

## Maintenance
Use one authoritative rule per responsibility; preserve essential offline summaries intentionally. For changes, update version and changelog, run `python tests/check_instructions.py`, and use `tests/SCENARIOS.md` in fresh independent chats to evaluate behavior. Run `python tests/mutation_tests.py` for seeded fault detection and follow `tests/BEHAVIORAL_PROTOCOL.md` for independent assistant trials. Structural tests are not proof that an AI follows instructions. Obtain approval per core AUTH before remote changes.
