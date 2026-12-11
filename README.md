# Claude/Copilot/LM Studio Test Handoff

This repository setup provides a shared file-based workflow for Claude Code, GitHub Copilot, and a local LM Studio model.

## Copy into an existing workspace

Clone this repository somewhere temporary, then copy its shared instruction and configuration files into the root of your VS Code project. For example, in PowerShell:

```powershell
git clone https://github.com/sharxbyte/test-agent-protocol.git "$env:TEMP\Test-Agent-Protocol"
$template = "$env:TEMP\Test-Agent-Protocol"
$workspace = (Get-Location).Path
Copy-Item "$template\AGENTS.md", "$template\CLAUDE.md" -Destination $workspace
Copy-Item "$template\.claude", "$template\.github" -Destination $workspace -Recurse
Copy-Item "$workspace\.claude\test_queue.example.json" "$workspace\.claude\test_queue.json"
Copy-Item "$workspace\.claude\lmstudio.env.example.ps1" "$workspace\.claude\lmstudio.env.ps1"
```

Run this from the target workspace root. These commands assume a clean target; for a workspace that already has any of these files or folders, merge them manually instead, because `Copy-Item` can replace project-specific instructions or settings. Adapt `HANDOFF.md` for the target project and merge the `.gitignore` entries rather than replacing that project's versions. The queue, error log, and LM Studio environment file are machine/workspace state and are intentionally excluded from Git. The example files are tracked so each workspace can create its own local copies.

## Shared files

- `AGENTS.md`: shared agent rules
- `CLAUDE.md`: Claude-specific import and hook notes
- `HANDOFF.md`: live handoff state
- `.claude/test_queue.json`: pending and failed test commands
- `.claude/test_queue.example.json`: clean starting queue for a new workspace
- `.claude/test_errors.log`: compact failures for agent handback
- `.claude/run_tests.py`: deterministic syntax and queue runner
- `.claude/local_worker.py`: LM Studio background triage worker
- `.claude/lmstudio.env.example.ps1`: starter local worker configuration

## Start LM Studio

1. Load a model supported by your LM Studio setup.
2. Set the local server context length to at least 32,768 tokens.
3. Start the LM Studio server on port `1234`.
4. Copy `.claude\lmstudio.env.example.ps1` to `.claude\lmstudio.env.ps1` and set `LMSTUDIO_MODEL` to the exact model identifier shown in LM Studio. Set the base URL values too if your server uses a different address or port.

To run the current queue once (the process exits after the batch, allowing an async chat command to hand control back):

```powershell
& '.claude\start_local_worker.ps1'
```

For a persistent watcher, opt in explicitly:

```powershell
& '.claude\start_local_worker.ps1' -Watch
```

For automatic return to chat, launch the one-shot command through the chat's asynchronous command runner. A separately opened terminal returns to its own prompt, not to the chat.

## Queue tests

Add tasks like this:

```json
{
  "tasks": [
    {
      "id": "feature-unit-tests",
      "cmd": "python -m pytest tests/test_feature.py -q",
      "status": "pending"
    }
  ]
}
```

Run the deterministic runner directly when needed:

```powershell
& '.claude\run_tests.ps1'
```

## Claude Stop hook

`.claude/settings.json` runs the Python runner whenever Claude ends a turn. If syntax or queued tests fail, Claude receives the compact log and continues troubleshooting instead of stopping.

In Claude Code, run `/hooks` to verify that the Stop hook is loaded.

## Point a separate Claude terminal at LM Studio

For a separate interactive Claude Code terminal:

```powershell
& '.claude\start_claude_local.ps1'
```

The script starts Claude with the LM Studio-compatible base URL and model name.
When finished, close that terminal. If it remains open in the same shell, run:

```powershell
& '.claude\stop_claude_local.ps1'
```

## Resume in Copilot

In VS Code Copilot Chat or Copilot CLI, run `/resume-handoff` and Copilot will read the shared handoff files and continue the work.
