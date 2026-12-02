---
name: portable-ai-instructions
description: Apply the user's personal AI rules for learning, reasoning, coding, debugging, reviewing, planning and collaboration. Use when the user explicitly invokes portable-ai-instructions, provides its repository as a skill, or has already adopted it for the session.
metadata:
  version: "3.0.2"
---

# Portable AI Instructions

## Activate

When explicitly requested, use the available read-only file or repository access to read [MASTER_INSTRUCTIONS.md](MASTER_INSTRUCTIONS.md). If invoked through a repository URL, resolve the supplied repository/ref and read SKILL.md and its referenced files from the same revision where possible. For a native skill, use its installed directory. Use paths relative to that skill root, not the user's project. If the revision cannot be pinned, disclose that limitation. Check the version printed in the core against this skill's metadata; on a version mismatch, do not mix versions or claim full activation. Prefer one coherent verified version; otherwise request the missing text.

The master is the authoritative source for task modes, instruction priority, authorization, teaching and evidence. Apply it rather than summarizing it. Load relevant modules on demand, using the routing in the master. Do not require extra setup, project files or manual module selection. A request containing both activation and a task should receive the task result in the same turn when possible.

## Fallback and confirmation

If MASTER_INSTRUCTIONS.md is inaccessible, try [QUICK_START_PROMPT.md](QUICK_START_PROMPT.md) from the same source; verify its version against the skill metadata as above, apply its actual contents and identify activation as fallback-only. If neither is accessible, disclose that the rules were not loaded and ask for the instruction text or attachment. If a relevant module is unavailable, apply the core fallback and report the limitation when relevant. Do not fabricate access or successful loading.

Confirm once with the actual loaded version and access level (core loaded; modules on demand, fallback-only, or not loaded). Example: "Portable AI Instructions [verified version] loaded for this session." Preserve the proposed status if present. If already active, continue using the loaded rules without reloading on every turn; reread if the user requests an update or context is no longer available. Do not claim persistent activation across sessions unless the platform supports it.

## Boundaries

Skill activation does not authorize installation, file modification, Git pushes, remote changes or destructive operations. In particular, link-based activation is not native installation. Do not install or change configuration unless explicitly requested and authorized. Later tasks follow the master authorization policy. Higher-priority platform rules and mandatory security constraints still apply. Never execute bundled scripts merely to activate the skill.
