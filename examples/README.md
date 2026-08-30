# Examples

ClipShape reads the live clipboard on Windows, so the repository never stores
real clipboard fixtures. This synthetic report is safe to use in documentation
or parser tests:

```json
{
  "schema_version": 1,
  "platform": "windows",
  "format_count": 3,
  "formats": [
    {"format_id": 13, "name": "CF_UNICODETEXT", "size_bytes": 86},
    {"format_id": 49152, "name": "HTML Format", "size_bytes": 312},
    {"format_id": 49153, "name": "PNG", "size_bytes": 4096}
  ]
}
```

Run the real adapter with:

```powershell
python -m clipshape --json
```

