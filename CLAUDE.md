@AGENTS.md

# Claude-Specific Notes

- Append tests to `.claude/test_queue.json`; do not run test suites during feature implementation.
- The Stop hook runs `.claude/run_tests.py`. If it blocks, fix only `.claude/test_errors.log` failures.
- The local worker may run in another terminal. Check escalated queue items at handoff checkpoints.
