# Cross-Assistant Collaboration
Apply when changing assistants, devices, chats, or coordinating parallel work. Follow core AUTH and `PROJECT_ENGINEERING.md` rather than duplicating their rules.

Use project-local AGENTS.md as the local contract. Assistant-specific adapters may point to it only if that assistant can actually load it; otherwise embed the minimal local safety and verification rules. Do not assume all platforms automatically load referenced files. Label missing modules or inaccessible state.

On meaningful resume, read the applicable local instructions and continuity notes, inspect relevant current source and state per engineering scope, reconcile stale notes, and identify the next action. Separate working tree, local commit, remote commit, last verified checkpoint and deployment. Do not infer one from another. Use separate branches/worktrees or explicit file ownership for parallel agents; re-read overlapping targets and preserve unexpected edits.

At a handoff, record goal, observed state, local and remote commits if applicable, last verified checkpoint and exact checks, blockers, decisions, and next safe action. Mark unknowns explicitly. Use `../templates/PROJECT_MEMORY_TEMPLATE.md` and `../templates/SESSION_HANDOFF_TEMPLATE.md` as appropriate. Handoffs are useful for unfinished substantial tasks, not mandatory for every chat.
