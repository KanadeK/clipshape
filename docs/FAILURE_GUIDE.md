# Failure guide

`clipshape` returns `2` for an operational or usage error and writes the
diagnostic to stderr. It never turns an API error into an empty clipboard.

## Non-Windows host

The current release calls the Win32 clipboard API and intentionally fails with a
clear message on other operating systems. Do not treat that as an empty
clipboard. Use a Windows runner or wait for a separately designed adapter.

## Clipboard locked

`OpenClipboard` can fail while another process owns the clipboard. Close the
copy/paste dialog or retry after the owner releases it. ClipShape does not loop
or steal ownership.

## Enumeration or size error

Keep the stderr message and retry once the clipboard is stable. A report is only
printed after every format has been enumerated. A zero `size_bytes` value is a
valid API result for formats whose data handle does not expose a global-memory
size; it is not a claim that the payload is empty.

## Unexpected output

For integrations, use `--json` and validate `schema_version == 1`. stdout is
reserved for the report; human diagnostics use stderr.

