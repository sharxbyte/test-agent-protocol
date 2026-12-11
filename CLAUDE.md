@AGENTS.md

# Claude-Specific Notes

- Append tests to `.claude/test_queue.json`; do not run test suites during feature implementation.
- The Stop hook runs `.claude/run_tests.py`. If it blocks, fix only `.claude/test_errors.log` failures.
- The local worker may run in another terminal. Check escalated queue items at handoff checkpoints.
- The local worker runs one batch and exits by default; use `-Watch` only for intentional persistent monitoring.

## Terminal & Background Process Rules

- NEVER call `getTerminalOutput` or `awaitTerminal` in a loop to check on running background commands or workers.
- Start background commands detached/async, or append test tasks to `.claude/test_queue.json`, and end your turn immediately.
- Do not wait for test execution inside a turn; `.claude/test_errors.log` will be checked on the next turn or via `sessionEnd` hooks.

## GitHub Authorship

- Never add the assistant or Copilot as a GitHub contributor, commit author, or co-author. Do not add assistant `Co-authored-by` trailers.
