"""Filesystem locations used by the KapOS hardware API."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
HARDWARE_DIR = REPO_ROOT / "hardware"
BUILD_DIR = HARDWARE_DIR / "build"
SIMULATOR_PATH = REPO_ROOT / "tools" / "hdl" / "HardwareSimulator.sh"


def default_hdl_path(chip_name: str) -> Path:
    return BUILD_DIR / f"{chip_name}.hdl"
