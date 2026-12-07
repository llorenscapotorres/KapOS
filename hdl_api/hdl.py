"""Minimal parser for nand2tetris HDL chip signatures."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


class HDLError(ValueError):
    """Raised when an HDL file cannot be understood."""


@dataclass(frozen=True)
class Pin:
    name: str
    width: int = 1


@dataclass(frozen=True)
class ChipSignature:
    name: str
    inputs: tuple[Pin, ...]
    outputs: tuple[Pin, ...]


_COMMENTS = re.compile(r"//[^\n]*|/\*.*?\*/", re.DOTALL)
_CHIP = re.compile(r"\bCHIP\s+([A-Za-z_]\w*)\s*\{")
_IN = re.compile(r"\bIN\b(.*?);", re.DOTALL)
_OUT = re.compile(r"\bOUT\b(.*?);", re.DOTALL)
_PIN = re.compile(
    r"^([A-Za-z_]\w*)\s*(?:\[\s*(\d+)\s*(?:\.\.\s*(\d+)\s*)?\])?$"
)


def _parse_pins(declaration: str, kind: str) -> tuple[Pin, ...]:
    pins: list[Pin] = []
    for raw in declaration.split(","):
        spec = raw.strip()
        if not spec:
            continue
        match = _PIN.match(spec)
        if match is None:
            raise HDLError(f"Invalid pin declaration in {kind}: {spec!r}")
        name, start, end = match.groups()
        if start is None:
            width = 1
        elif end is None:
            width = int(start)
        else:
            width = int(end) - int(start) + 1
        if width <= 0:
            raise HDLError(f"Invalid pin width in {kind}: {spec!r}")
        pins.append(Pin(name=name, width=width))
    return tuple(pins)


def parse_hdl(path: str | Path) -> ChipSignature:
    """Read the CHIP declaration from an HDL file."""
    hdl_path = Path(path)
    text = _COMMENTS.sub("", hdl_path.read_text(encoding="utf-8"))

    chip = _CHIP.search(text)
    inputs = _IN.search(text)
    outputs = _OUT.search(text)
    if chip is None or inputs is None or outputs is None:
        raise HDLError(f"Cannot find CHIP/IN/OUT declarations in {hdl_path}")

    return ChipSignature(
        name=chip.group(1),
        inputs=_parse_pins(inputs.group(1), "IN"),
        outputs=_parse_pins(outputs.group(1), "OUT"),
    )
