"""Python interface for the KapOS ALU8 chip."""

from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum
from pathlib import Path
from typing import Iterable

from ..chip import Chip
from ..paths import default_hdl_path


class ALUOp(IntEnum):
    ADD = 0b000
    SUB = 0b001
    AND = 0b010
    OR = 0b011
    XOR = 0b100
    NOT = 0b101


@dataclass(frozen=True)
class ALUResult:
    out: int
    ov: bool
    cout: bool
    zr: bool
    ng: bool


class ALU8(Chip):
    """8-bit ALU.

    Example:
        >>> alu = ALU8()
        >>> result = alu.execute(ALUOp.ADD, 3, 5)
        >>> result.out
        8
    """

    def __init__(
        self,
        hdl_path: str | Path | None = None,
        *,
        simulator: str | Path | None = None,
        search_dirs: Iterable[str | Path] | None = None,
        timeout: float = 60.0,
    ) -> None:
        super().__init__(
            hdl_path or default_hdl_path("ALU8"),
            simulator=simulator,
            search_dirs=search_dirs,
            timeout=timeout,
        )

    def execute(self, opcode: int | ALUOp, a: int, b: int = 0) -> ALUResult:
        values = self.run(x=a, y=b, op=int(opcode))
        return ALUResult(
            out=int(values["out"]),
            ov=bool(values["ov"]),
            cout=bool(values["cout"]),
            zr=bool(values["zr"]),
            ng=bool(values["ng"]),
        )


__all__ = ["ALU8", "ALUOp", "ALUResult"]
