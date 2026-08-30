"""Command-line entry point for ClipShape."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .model import ClipboardBackend, ClipboardReport, inspect_formats
from .windows import ClipboardError, WindowsClipboard


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="clipshape",
        description="List Windows clipboard formats without reading their contents.",
    )
    parser.add_argument("--json", action="store_true", help="emit schema-versioned JSON")
    parser.add_argument("--version", action="version", version=f"clipshape {__version__}")
    return parser


def _text(report: ClipboardReport) -> str:
    lines = [f"Clipboard formats: {report.format_count}"]
    for item in report.formats:
        lines.append(f"- {item.name} (id={item.format_id}, {item.size_bytes} bytes)")
    if not report.formats:
        lines.append("- empty")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None, *, backend: ClipboardBackend | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        report = inspect_formats(backend or WindowsClipboard())
    except ClipboardError as error:
        print(f"clipshape: {error}", file=sys.stderr)
        return 2
    output = report.to_json() if args.json else _text(report)
    sys.stdout.write(output)
    return 0
