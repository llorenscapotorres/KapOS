"""Batch execution of nand2tetris Hardware Simulator test scripts.

The simulator reads a .tst script, evaluates the chip, and writes the rows
produced by ``output`` commands to the file named by ``output-file``.  This
module generates that script in a temporary folder, runs the simulator, and
returns the contents of the output file.  No .cmp file is needed.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Iterable, Mapping, Sequence

from .hdl import ChipSignature, Pin
from .paths import SIMULATOR_PATH

PinValue = int | bool
Step = Mapping[str, str]


class SimulationError(RuntimeError):
    """Raised when the Hardware Simulator cannot run a test script."""


def format_value(value: PinValue, width: int, name: str) -> str:
    """Convert a Python value to the binary string expected by ``set``."""
    if isinstance(value, bool):
        value = int(value)
    if not isinstance(value, int):
        raise TypeError(f"{name} must be an int or bool, got {type(value).__name__}")
    if not 0 <= value < (1 << width):
        raise ValueError(f"{name}={value} does not fit in {width} bit(s)")
    return format(value, f"0{width}b")


def build_test_script(
    hdl_name: str,
    signature: ChipSignature,
    steps: Sequence[Step],
) -> str:
    """Generate a .tst script that outputs one row per step."""
    output_list = " ".join(
        f"{pin.name}%B1.{pin.width}.3" for pin in signature.outputs
    )
    lines = [
        f"load {hdl_name},",
        "output-file result.out,",
        f"output-list {output_list};",
    ]
    for step in steps:
        for pin in signature.inputs:
            lines.append(f"set {pin.name} %B{step[pin.name]},")
        lines.extend(("eval,", "output;"))
    return "\n".join(lines) + "\n"


def parse_output(
    text: str,
    outputs: Sequence[Pin],
    expected_rows: int,
) -> list[dict[str, PinValue]]:
    """Parse the table written by the ``output`` commands."""
    rows: list[list[str]] = []
    for line in text.splitlines():
        line = line.strip()
        if not (line.startswith("|") and line.endswith("|")):
            continue
        rows.append([cell.strip() for cell in line[1:-1].split("|")])

    if not rows:
        raise SimulationError("The Hardware Simulator produced no output table")

    data_rows = rows[1:]
    if len(data_rows) != expected_rows:
        raise SimulationError(
            f"Expected {expected_rows} output row(s), got {len(data_rows)}"
        )

    results: list[dict[str, PinValue]] = []
    for row in data_rows:
        if len(row) != len(outputs):
            raise SimulationError(
                f"Expected {len(outputs)} column(s), got {len(row)}: {row!r}"
            )
        values: dict[str, PinValue] = {}
        for pin, cell in zip(outputs, row):
            try:
                value = int(cell, 2)
            except ValueError as exc:
                raise SimulationError(
                    f"Invalid binary value {cell!r} for output {pin.name}"
                ) from exc
            values[pin.name] = bool(value) if pin.width == 1 else value
        results.append(values)
    return results


def _stage_hdl_files(
    target: Path,
    search_dirs: Iterable[Path],
    sandbox: Path,
) -> None:
    """Expose the target chip and its dependencies in the temporary folder."""
    seen = {target.name}
    (sandbox / target.name).symlink_to(target)
    for directory in search_dirs:
        if not directory.is_dir():
            continue
        for hdl in sorted(directory.glob("*.hdl")):
            if hdl.name in seen:
                continue
            (sandbox / hdl.name).symlink_to(hdl)
            seen.add(hdl.name)


def _stage_simulator(simulator: Path, sandbox: Path) -> Path:
    """Copy the simulator launcher so its preferences stay in the sandbox."""
    suite = simulator.parent
    staged = sandbox / simulator.name
    shutil.copy2(simulator, staged)

    bin_dir = sandbox / "bin"
    bin_dir.mkdir()
    for name in ("classes", "lib"):
        source = suite / "bin" / name
        if source.exists():
            (bin_dir / name).symlink_to(source)
    for name in ("builtInChips", "builtInVMCode", "OS"):
        source = suite / name
        if source.exists():
            (sandbox / name).symlink_to(source)
    return staged


def run_test_script(
    script: str,
    *,
    hdl_path: Path,
    search_dirs: Iterable[Path],
    simulator: Path = SIMULATOR_PATH,
    timeout: float = 60.0,
) -> str:
    """Run a .tst script in batch mode and return its .out file contents."""
    if not simulator.is_file():
        raise SimulationError(f"Hardware Simulator not found: {simulator}")

    with tempfile.TemporaryDirectory(prefix="hdl-api-sim-") as tmp_dir:
        sandbox = Path(tmp_dir)
        _stage_hdl_files(hdl_path, search_dirs, sandbox)
        staged_simulator = _stage_simulator(simulator, sandbox)

        tst_path = sandbox / "test.tst"
        tst_path.write_text(script, encoding="utf-8")

        try:
            process = subprocess.run(
                ["sh", str(staged_simulator), str(tst_path)],
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            raise SimulationError(
                f"Hardware Simulator timed out after {timeout}s"
            ) from exc

        output_path = sandbox / "result.out"
        console = (process.stdout + process.stderr).strip()
        if process.returncode != 0 or not output_path.is_file():
            raise SimulationError(
                "Hardware Simulator failed "
                f"(exit {process.returncode}):\n{console}\n"
                f"--- test script ---\n{script}"
            )
        return output_path.read_text(encoding="utf-8")
