Follow all rules in `AGENTS.md` at the repository root.

## Seamless Handoff

1. Read `HANDOFF.md`, `.claude/test_queue.json`, and `.claude/test_errors.log` if it exists.
2. Do not run full test suites interactively. Append test commands to `.claude/test_queue.json`.
3. Update `HANDOFF.md` after every completed milestone or blocker.
4. If an escalated or failed test exists, troubleshoot it before continuing feature work.

## Terminal & Background Process Rules

- NEVER call `getTerminalOutput` or `awaitTerminal` in a loop to check on running background commands or workers.
- Start background commands detached/async, or append test tasks to `.claude/test_queue.json`, and end your turn immediately.
- Do not wait for test execution inside a turn; `.claude/test_errors.log` will be checked on the next turn or via `sessionEnd` hooks.
- The local worker runs one queue batch and exits by default; use `-Watch` only when persistent monitoring is intended.

## GitHub Authorship

- Never add the assistant or Copilot as a GitHub contributor, commit author, or co-author. Do not add assistant `Co-authored-by` trailers.
