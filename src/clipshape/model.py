"""Portable report model; this module never touches the system clipboard."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from typing import Iterable, Protocol


class ClipboardBackend(Protocol):
    """The minimal metadata-only contract used by the report layer."""

    def formats(self) -> Iterable["ClipboardFormat"]:
        ...


@dataclass(frozen=True, slots=True)
class ClipboardFormat:
    """One advertised clipboard format and its global-memory payload size."""

    format_id: int
    name: str
    size_bytes: int


@dataclass(frozen=True, slots=True)
class ClipboardReport:
    """Stable, content-free output for humans and scripts."""

    schema_version: int
    platform: str
    format_count: int
    formats: tuple[ClipboardFormat, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "schema_version": self.schema_version,
            "platform": self.platform,
            "format_count": self.format_count,
            "formats": [asdict(item) for item in self.formats],
        }

    def to_json(self) -> str:
        return json.dumps(self.as_dict(), ensure_ascii=False, indent=2) + "\n"


def inspect_formats(backend: ClipboardBackend) -> ClipboardReport:
    """Build a report from metadata supplied by a clipboard backend."""

    formats = tuple(backend.formats())
    return ClipboardReport(
        schema_version=1,
        platform="windows",
        format_count=len(formats),
        formats=formats,
    )

