# ClipShape project rules

- Keep the runtime dependency-free and Windows-first.
- `inspect` is read-only: never write clipboard data, history, or telemetry.
- Keep stdout machine-readable when `--json` is selected; diagnostics go to stderr.
- Do not add clipboard content to tests, fixtures, reports, or logs.
- Use the documented exit codes: `0` success, `2` usage or operating-system error.

