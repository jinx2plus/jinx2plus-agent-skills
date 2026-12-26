---
name: token-budget
description: Reduce model input from large logs, command output, datasets, repository searches, and long T3 handoffs. Use when asked to save tokens, when tool output is large, or when resuming a long task.
---

# Token Budget

Default for this task: load [caveman](../caveman/SKILL.md) and apply its answer-first style to user-facing chat. Keep the user’s language, exact technical evidence, and required caveats. This default ends with the task. Provide extra detail when asked. Treat "stop caveman" or "normal mode" as an opt-out for the rest of the session unless the user re-enables it.

Reduce tool output before it enters the conversation. Keep enough evidence to verify and finish the task.

- Start from the named file, symbol, run, or time window. For code, locate with `rg -l` or `rg -n`, then read the relevant ranges. Increase scope when the first pass leaves a material question unresolved.
- For logs and tests, return the command’s real exit status, summary counts, and a few exact failure lines with file and line or timestamp. Filter on disk or in the shell rather than truncating a tool result after it arrives. If more matches exist, identify the output as a sample and keep the raw evidence where authorized.
- For tables, JSON, and geospatial data, compute counts, bounds, schema, or aggregates locally. Select only required columns and a small labeled sample. Preserve units, CRS, time zone, null handling, and any verification that affects the conclusion.
- Reuse evidence already in context until the underlying state changes. Batch independent reads where useful. On T3 handoff, carry the current goal, constraints, verified state, next action, and artifact links. Retrieve older items when they resolve a specific gap.

PowerShell example for an existing log. Search a bounded number of matching lines while retaining their original line numbers.

```powershell
rg -n -i -m 12 --max-columns 320 --max-columns-preview 'error|fatal|exception|traceback' $logPath
```

Use the application’s exact error pattern when known. A missing match does not prove success. Capture an external command’s `$LASTEXITCODE` immediately and preserve decisive warnings even when it is zero. Report measured token counts only from comparable runs with actual usage data.
