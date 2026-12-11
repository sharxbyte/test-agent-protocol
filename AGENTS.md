# Shared Agent Workflow

## Test Handoff

- Do not run full test suites or exploratory verification commands while implementing features.
- Append test work to `.claude/test_queue.json` using `{"id":"short-name","cmd":"pytest tests/test_example.py -q","status":"pending"}`.
- Update `HANDOFF.md` after each completed file or subtask.
- Troubleshoot only syntax/test failures in `.claude/test_errors.log` or tasks with `"status":"escalate"`.
- Preserve targeted tests for new or changed behavior.

## Handoff State

Maintain `HANDOFF.md` at the repository root in fewer than 60 lines:

- **Active Goal**
- **Completed**
- **In Progress / Next Steps**
- **Blockers / Open Errors**

At takeover, read `HANDOFF.md`, `.claude/test_errors.log` if it exists, and `.claude/test_queue.json`.

## Windows and PowerShell

- Windows paths use backslashes.
- Use single quotes for literal PowerShell strings and Python scripts for long or complex commands.
- Quote paths containing spaces and use `& 'path'` for executable paths.
- Keep `.claude/test_errors.log` and `.claude/test_queue.json` as shared machine state.

## Terminal & Background Process Rules

- NEVER call `getTerminalOutput` or `awaitTerminal` in a loop to check on running background commands or workers.
- Start background commands detached/async, or append test tasks to `.claude/test_queue.json`, and end your turn immediately.
- Do not wait for test execution inside a turn; `.claude/test_errors.log` will be checked on the next turn or via `sessionEnd` hooks.
- The local worker runs one queue batch and exits by default; use `-Watch` only when a persistent watcher is intended.

## GitHub Authorship

- Never add the assistant or Copilot as a GitHub contributor, commit author, or co-author. Do not add assistant `Co-authored-by` trailers.
