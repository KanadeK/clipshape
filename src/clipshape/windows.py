"""Windows clipboard adapter using metadata-only Win32 calls."""

from __future__ import annotations

import ctypes
import os
from ctypes import wintypes

from .model import ClipboardFormat


class ClipboardError(RuntimeError):
    """A clipboard operation could not be completed."""


_STANDARD_FORMATS = {
    1: "CF_TEXT",
    2: "CF_BITMAP",
    3: "CF_METAFILEPICT",
    4: "CF_SYLK",
    5: "CF_DIF",
    6: "CF_TIFF",
    7: "CF_OEMTEXT",
    8: "CF_DIB",
    9: "CF_PALETTE",
    10: "CF_PENDATA",
    11: "CF_RIFF",
    12: "CF_WAVE",
    13: "CF_UNICODETEXT",
    14: "CF_ENHMETAFILE",
    15: "CF_HDROP",
    16: "CF_LOCALE",
    17: "CF_DIBV5",
    18: "CF_DSPTEXT",
    19: "CF_DSPBITMAP",
    20: "CF_DSPMETAFILEPICT",
    21: "CF_DSPRIF",
    22: "CF_DSPENHMETAFILE",
    0x0080: "CF_OWNERDISPLAY",
    0x0081: "CF_DSPTEXT",
    0x0082: "CF_DSPBITMAP",
    0x0083: "CF_DSPMETAFILEPICT",
    0x008E: "CF_DSPENHMETAFILE",
}


def _last_error(prefix: str) -> ClipboardError:
    error = ctypes.get_last_error()
    return ClipboardError(f"{prefix} (Win32 error {error})")


class WindowsClipboard:
    """Enumerate clipboard formats without dereferencing clipboard payloads."""

    def __init__(self) -> None:
        if os.name != "nt":
            raise ClipboardError("ClipShape requires Windows (the Win32 clipboard API is unavailable)")
        self._user32 = ctypes.WinDLL("user32", use_last_error=True)
        self._kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        self._configure_api()

    def _configure_api(self) -> None:
        self._user32.OpenClipboard.argtypes = [wintypes.HWND]
        self._user32.OpenClipboard.restype = wintypes.BOOL
        self._user32.CloseClipboard.argtypes = []
        self._user32.CloseClipboard.restype = wintypes.BOOL
        self._user32.EnumClipboardFormats.argtypes = [wintypes.UINT]
        self._user32.EnumClipboardFormats.restype = wintypes.UINT
        self._user32.GetClipboardData.argtypes = [wintypes.UINT]
        self._user32.GetClipboardData.restype = wintypes.HANDLE
        self._user32.GetClipboardFormatNameW.argtypes = [
            wintypes.UINT,
            wintypes.LPWSTR,
            ctypes.c_int,
        ]
        self._user32.GetClipboardFormatNameW.restype = ctypes.c_int
        self._kernel32.GlobalSize.argtypes = [wintypes.HGLOBAL]
        self._kernel32.GlobalSize.restype = ctypes.c_size_t

    def formats(self) -> list[ClipboardFormat]:
        if not self._user32.OpenClipboard(None):
            raise _last_error("OpenClipboard failed; another process may own the clipboard")
        try:
            return self._enumerate()
        finally:
            self._user32.CloseClipboard()

    def _enumerate(self) -> list[ClipboardFormat]:
        result: list[ClipboardFormat] = []
        current = 0
        while True:
            current = self._user32.EnumClipboardFormats(current)
            if current == 0:
                error = ctypes.get_last_error()
                if error:
                    raise ClipboardError(f"EnumClipboardFormats failed (Win32 error {error})")
                return result
            handle = self._user32.GetClipboardData(current)
            if not handle:
                raise _last_error(f"GetClipboardData failed for format {current}")
            result.append(
                ClipboardFormat(
                    format_id=int(current),
                    name=self._format_name(int(current)),
                    size_bytes=int(self._kernel32.GlobalSize(handle)),
                )
            )

    def _format_name(self, format_id: int) -> str:
        standard = _STANDARD_FORMATS.get(format_id)
        if standard is not None:
            return standard
        buffer = ctypes.create_unicode_buffer(256)
        length = self._user32.GetClipboardFormatNameW(format_id, buffer, len(buffer))
        if length:
            return buffer.value[:length]
        if ctypes.get_last_error():
            raise _last_error(f"GetClipboardFormatNameW failed for format {format_id}")
        return f"registered:{format_id}"

