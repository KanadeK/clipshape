# Research and overlap audit

This is a bounded selection record, not a claim that no similar code exists.

## Local inventory

The workspace already contains clipboard-adjacent and developer-tool projects,
but no project whose sole contract is a one-shot, content-free Windows clipboard
format inventory. Existing local families cover paths, archives, logs,
calendars, documents, releases, and repository hygiene; those were excluded.

## Public candidates checked

- [`martona/clipp`](https://github.com/martona/clipp) is a LAN clipboard sync and history application.
- [`georgemandis/copycat`](https://github.com/georgemandis/copycat) is a cross-platform clipboard CLI and C ABI library,
  including read/write operations.
- [`aodihis/zeclip`](https://github.com/aodihis/zeclip) is a Windows GUI clipboard viewer that displays content.
- [`dbakuntsev/simply.clipboard-monitor`](https://github.com/dbakuntsev/simply.clipboard-monitor) is a Windows GUI monitor with previews.

These projects validate that clipboard tooling is useful, while their primary
products are sync, persistence, GUI viewing, or content access. ClipShape takes
the narrower privacy boundary: enumerate advertised formats and global sizes,
without dereferencing or returning payload bytes. The implementation is a
metadata diagnostic, not a clipboard manager or viewer.

## Decision

Build a dependency-free Windows CLI with a test-injected backend, explicit
failure codes, and a stable JSON envelope. The repository will not claim that
format presence proves the payload is valid or safe, and it will not promise
non-Windows support in v0.1.0.
