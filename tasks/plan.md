# ClipShape delivery plan

## Done

- Define the content-free Windows clipboard metadata contract.
- Implement the Win32 adapter, text output, JSON output, and explicit failures.
- Add unit tests, examples, failure guidance, CI, packaging, and release documents.

## Remaining release gates

- Run the local test, wheel, and entry-point checks on this Windows host.
- Review the exact child-repository diff and commit only ClipShape files.
- Create the public GitHub repository, push `main`, create a version tag/release, and verify the published install path.
- Send the requested completion email only after the public repository and release are verified.
