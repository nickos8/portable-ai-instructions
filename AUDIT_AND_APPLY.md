# v3.0.1 candidate: review and application
Baseline: `main` at `416bbeb4ad6aaae278ac153628a150af91a83873`, v2.0.0. GitHub read-only inspection of all 25 files; no remote mutations. This is an overlay, not a complete clone. Keep all original files not explicitly replaced. Version is proposed, not released.

## Findings
- Master §2 lines 18–31, 76–80 permits a tiny factual exception; Quick Start line 10 and Teaching module line 5 prohibit shortening simply because the topic is simple. Route direct questions separately.
- Master §2 line 31 can require repeated or recursive Feynman introductions; name it once per interactive session, or teach it explicitly if requested.
- Master §2 line 35 and §3 line 86 conflict in practice with comprehensive flows and artifacts; §3 line 88 and §22 line 343 only partly clarify the exception. Full references are not interactive lessons.
- Master §9 lines 200–206 always asks for teach-back on errors; Coding module line 20 limits it to learning exercises. Separate Execute and Teach.
- Master §19 line 312 and Learning module line 47 ask for each GitHub action approval; Master §20 line 327 avoids low-risk confirmation. Not a direct safety conflict, but inconsistent approval granularity. Preserve approval before any remote mutation; proposed single approval covers only exact disclosed batch.
- Engineering lines 21, 25–27 unconditionally write decision/memory docs on initiation while experiment tier does not need them. Apply documentation tiers before creation.
- Master §24 and Engineering line 74 require checkpoint order; Handoff template lines 28–29 list memory before decisions. Put evidence, decisions, memory, learning in that order.
- Master §19 lines 306–309, Learning module line 17 and learning index require confirmation before recording, while New and Practicing imply incomplete mastery. Allow incomplete records without promotion; independent evidence is required for Can Explain/Can Apply.
- Master §2 lines 78 and §6 line 143 create ambiguity about memory aids before confirmed learning. Teach with reasoning first and optional qualified recall clues.
- Master §5 line 130 assumes tracking across context; Collaboration line 3 notes varying capabilities. Track only accessible context, don't promise persistence.
- Master §16, Career lines 5–12 and Quick Start line 32 duplicate a personal baseline; repo is public despite README line 6 calling it private. Keep the profile private and update it independently. Existing Git history is unchanged.
- Master §18 and README priority list do not explicitly reconcile current requests with project authorization; core AUTH clarifies non-waivable constraints and scope. Tool content is not authorization.

## Apply safely
1. Download and extract the overlay outside your repository.
2. Inspect your local state (`git status --short --untracked-files=all`, `git branch -vv`) and compare with the inspected commit. Preserve local edits; don't blindly overwrite changed paths.
3. After approving, create a review branch from the intended base. Copy the replacement master, quick start, README, eight modules and two templates, and add the tests. Keep existing `SECURITY_CHECKLIST.md`, `.gitignore`, other templates and learning files.
4. Prepend `CHANGELOG_ENTRY.md` to the existing changelog beneath its heading; make the two text edits listed in `learning/POLICY_MIGRATION.md`. Do not install the two migration notes as permanent rules. `AUDIT_AND_APPLY.md` is optional audit documentation.
5. Run `python tests/check_instructions.py`; inspect `git diff` and `git status`. Perform fresh-chat scenarios in `tests/SCENARIOS.md` with baseline/candidate using the same assistant and fixture. Review and authorize publication separately. Do not replace the existing changelog or learning records with empty copies.

## Validation scope
The previous v3.0.0 review is historical. See the current `tests/STRUCTURAL_RESULTS.txt`, `tests/BEHAVIORAL_PROTOCOL.md`, and `tests/VALIDATION_REPORT.md` for v3.0.1 validation and remaining release gates. The candidate preserves essential safety and full interactive Feynman teaching, but deliberately changes their scope, mastery evidence policy and approval granularity. Review these changes before adoption.
