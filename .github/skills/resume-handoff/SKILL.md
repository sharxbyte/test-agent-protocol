---
name: resume-handoff
description: Resume work from Claude Code using shared handoff state
disable-model-invocation: true
---
Read `AGENTS.md`, `HANDOFF.md`, `.claude/test_queue.json`, and `.claude/test_errors.log` if it exists.

1. Check `git status` and `git diff --stat` if this repository is initialized.
2. If `.claude/test_errors.log` exists or any queued task is `"status":"escalate"`, fix those issues first.
3. Otherwise continue from **In Progress / Next Steps** in `HANDOFF.md`.
4. Append new test commands to `.claude/test_queue.json` and update `HANDOFF.md` as work completes.
