# Contributing

Keep ClipShape narrow: one-shot, content-free Windows clipboard shape diagnostics.

Before a change, state the user-visible behavior and the evidence that will verify it. Do not add clipboard history, payload decoding, GUI behavior, network access, or a second output authority without changing [SPEC.md](SPEC.md) first.

Run the local gate:

```powershell
python scripts/check.py
```

Changes to Win32 calls must include a focused test or a documented manual verification step. Keep public JSON fields backwards-compatible within schema version `1`; intentional contract changes require a changelog entry.
