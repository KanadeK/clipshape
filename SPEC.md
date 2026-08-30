# Spec: ClipShape

## Objective

ClipShape is a one-shot Windows CLI that answers a narrowly defined question:
which clipboard formats are currently advertised, and how large is each payload?
It must not read payload bytes, persist clipboard history, modify the clipboard,
or contact a network service. This makes rich-text paste problems diagnosable
without exposing copied secrets.

## Commands

```text
python -m pip install .
python -m clipshape --help
python -m clipshape
python -m clipshape --json
python scripts/check.py
```

`0` means the clipboard was inspected successfully, including an empty clipboard.
`2` means invalid arguments, a non-Windows host, or a Windows clipboard API error.

## Project Structure

```text
src/clipshape/       Runtime package and Windows adapter
tests/               Backend-free unit and CLI tests
examples/            Safe synthetic report fixture and usage notes
docs/                Research and failure repair guidance
scripts/check.py     Reproducible local gate
```

## Code Style

The Windows API adapter is isolated from the report model and CLI. Public data is
represented by frozen dataclasses. The CLI dependency-injects a backend in tests:

```python
report = inspect_clipboard(backend)
print(report.to_json())
```

Use descriptive names, explicit types, and fail loudly on API errors.

## Testing Strategy

- Unit tests cover ordering, standard/custom format names, empty clipboards,
  size reporting, JSON output, and all expected failure paths.
- Tests use a fake backend and never depend on or expose the host clipboard.
- The Windows acceptance command runs the real ctypes adapter: `python -m clipshape --json`.
- The local gate compiles the package, runs the unittest suite, builds a wheel,
  and checks the working tree for whitespace errors.

## Boundaries

- Always: remain read-only; preserve JSON schema stability; keep errors on stderr.
- Ask first: adding non-standard runtime dependencies, clipboard history, or any
  network/sync feature.
- Never: print clipboard contents, store payloads, bypass Windows access controls,
  or claim cross-platform support that has not been implemented.

## Success Criteria

- A real Windows machine can enumerate current clipboard formats without reading
  their payloads.
- `--json` is valid, stable, and contains names, numeric IDs, and byte sizes only.
- Empty and locked clipboard states are distinguishable by exit code and message.
- Unit tests, packaging, documentation, and CI all pass from a clean checkout.

## Open Questions

None for v0.1.0. Non-Windows support is deliberately out of scope.

