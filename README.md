# ClipShape

ClipShape is a small Windows CLI that reports the *shape* of the current clipboard without reading clipboard payload bytes.

It answers one narrow diagnostic question: which native clipboard formats are currently present, what are their numeric IDs, and how large are their Win32 global-memory handles?

## Why it exists

Clipboard viewers and managers inspect or retain content. ClipShape is for troubleshooting a clipboard pipeline when content must stay private. It performs one inspection, prints one report, and exits. It has no history, GUI, sync, network access, or payload decoder.

## Requirements

- Windows 10 or later
- Python 3.11 or later

The package has no runtime dependencies.

## Install and use

```powershell
python -m pip install clipshape
clipshape
clipshape --json
```

Example text output:

```text
Clipboard formats: 2
- CF_UNICODETEXT (id=13, 42 bytes)
- CF_TEXT (id=1, 42 bytes)
```

JSON output uses schema version `1`:

```json
{
  "schema_version": 1,
  "platform": "windows",
  "format_count": 2,
  "formats": [
    {"format_id": 13, "name": "CF_UNICODETEXT", "size_bytes": 42},
    {"format_id": 1, "name": "CF_TEXT", "size_bytes": 42}
  ]
}
```

`size_bytes` is the size reported by Win32 `GlobalSize` for the format's handle. It is not a character count, decoded content length, or guarantee that the payload is meaningful. Registered formats are named through Win32's format-name API; unknown unnamed IDs are reported as `registered:<id>`.

## Privacy and limits

ClipShape calls only the Win32 clipboard enumeration, format-name, handle, and global-size APIs. It never calls `GlobalLock`, copies bytes, decodes text/images/files, stores history, or sends data elsewhere. The process still asks Windows for clipboard format metadata, so it is not a security boundary against a hostile operating system or another process observing the same clipboard.

The command reports the clipboard at one instant. It does not explain which application wrote it, repair clipboard ownership, or make a locked clipboard available.

## Exit codes and failure guide

- `0`: report produced, including an empty clipboard
- `2`: ClipShape could not access the Windows clipboard or is running on a non-Windows platform

See [docs/FAILURE_GUIDE.md](docs/FAILURE_GUIDE.md) for actionable diagnosis and [examples/README.md](examples/README.md) for automation examples.

## Development

```powershell
python scripts/check.py
```

The check runs unit tests and builds a wheel without network access. CI runs the same check on Windows and Ubuntu; the Windows job additionally exercises the platform guard and package entry point.

See [SPEC.md](SPEC.md), [tasks/plan.md](tasks/plan.md), and [CONTRIBUTING.md](CONTRIBUTING.md) before changing the contract.

## License

MIT. See [LICENSE](LICENSE).
