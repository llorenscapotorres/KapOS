"""Generic Python wrapper around a nand2tetris HDL chip."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Mapping

from .hdl import ChipSignature, parse_hdl
from .paths import BUILD_DIR, SIMULATOR_PATH
from .simulator import (
    PinValue,
    SimulationError,
    build_test_script,
    format_value,
    parse_output,
    run_test_script,
)


class Chip:
    """Execute a combinational HDL chip through the official simulator.

    Example:
        >>> chip = Chip("hardware/build/And.hdl")
        >>> chip.run(a=1, b=0)
        {'out': False}
    """

    def __init__(
        self,
        hdl_path: str | Path,
        *,
        simulator: str | Path | None = None,
        search_dirs: Iterable[str | Path] | None = None,
        timeout: float = 60.0,
    ) -> None:
        self.hdl_path = Path(hdl_path).expanduser().resolve()
        if not self.hdl_path.is_file():
            raise FileNotFoundError(
                f"HDL file not found: {self.hdl_path}\n"
                "Run 'sh hardware/build.sh' to generate hardware/build/."
            )

        self.signature: ChipSignature = parse_hdl(self.hdl_path)
        self.timeout = timeout
        self.simulator = Path(simulator) if simulator is not None else None

        if search_dirs is None:
            candidates = [self.hdl_path.parent, BUILD_DIR]
        else:
            candidates = [Path(directory) for directory in search_dirs]
        self.search_dirs = list(dict.fromkeys(path.resolve() for path in candidates))

    @property
    def inputs(self) -> tuple[str, ...]:
        return tuple(pin.name for pin in self.signature.inputs)

    @property
    def outputs(self) -> tuple[str, ...]:
        return tuple(pin.name for pin in self.signature.outputs)

    def run(self, **inputs: PinValue) -> dict[str, PinValue]:
        """Evaluate the chip once with the given input values."""
        return self.run_values(inputs)

    def run_values(self, inputs: Mapping[str, PinValue]) -> dict[str, PinValue]:
        """Like ``run`` but takes a mapping, for pins named like keywords."""
        return self.run_many([inputs])[0]

    def run_many(
        self,
        cases: Iterable[Mapping[str, PinValue]],
    ) -> list[dict[str, PinValue]]:
        """Evaluate several input vectors in a single simulator invocation."""
        steps = [self._normalize_inputs(case) for case in cases]
        if not steps:
            return []

        script = build_test_script(self.hdl_path.name, self.signature, steps)
        text = self._run_script(script)
        return parse_output(text, self.signature.outputs, len(steps))

    def _run_script(self, script: str) -> str:
        """Run a custom .tst script; used by typed/clocked components."""
        return run_test_script(
            script,
            hdl_path=self.hdl_path,
            search_dirs=self.search_dirs,
            simulator=self.simulator or SIMULATOR_PATH,
            timeout=self.timeout,
        )

    def _normalize_inputs(self, inputs: Mapping[str, PinValue]) -> dict[str, str]:
        expected = {pin.name: pin for pin in self.signature.inputs}
        missing = [name for name in expected if name not in inputs]
        unknown = [name for name in inputs if name not in expected]
        if missing:
            raise ValueError(
                f"Missing input(s) for {self.signature.name}: {', '.join(missing)}"
            )
        if unknown:
            raise ValueError(
                f"Unknown input(s) for {self.signature.name}: {', '.join(unknown)}"
            )
        return {
            name: format_value(inputs[name], pin.width, name)
            for name, pin in expected.items()
        }

    def __repr__(self) -> str:
        return f"{type(self).__name__}({str(self.hdl_path)!r})"


__all__ = ["Chip", "PinValue", "SimulationError"]
