# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""The genomics-only start: the framework's kernel plus this module and its distribution file, nothing else, through the SDK's start harness
(<drishti.home>/sdk/harness/sdk_harness.py, shipped by the framework's `build sdk`).

The module is built first (`mvn -s <drishti.home>/sdk/settings.xml -Ddrishti.home=<drishti.home> verify`, which packs java/genomics/target/dmod/genomics-0.1.1.dmod
and runs the fourteen conformance checks). Run:  DRISHTI_HOME=<install> python3 -m pytest -q tests/test_start.py

One JVM, heavy: one at a time."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
HOME = Path(os.environ.get("DRISHTI_HOME", "")) if os.environ.get("DRISHTI_HOME") else None
HARNESS = HOME / "sdk" / "harness" / "sdk_harness.py" if HOME else None
DMOD = ROOT / "java" / "genomics" / "target" / "dmod" / "genomics-0.1.1.dmod"
DISTRIBUTION = ROOT / "distribution" / "drishti.genomics.yaml"

pytestmark = [pytest.mark.module_genomics,
              pytest.mark.skipif(HARNESS is None or not HARNESS.is_file(), reason="needs DRISHTI_HOME: a framework install whose `build sdk` shipped sdk/harness"),
              pytest.mark.skipif(not DMOD.is_file(), reason="needs the built module: mvn -s <home>/sdk/settings.xml -Ddrishti.home=<home> verify")]


def start(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HARNESS), "start-check", "--home", str(HOME), *args], capture_output=True, text=True, timeout=600)


def test_the_kernel_and_genomics_start_with_nothing_else():
    r = start("--module", str(DMOD), "--distribution", str(DISTRIBUTION), "--expect-module", "genomics", "--only-modules",
              "--forbid-word", "counterparty", "--forbid-word", "simm", "--forbid-word", "desk")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "genomics" in r.stdout


def test_without_the_module_the_distribution_is_refused_by_name_not_half_started():
    """The distribution requires the module: no .dmod dropped in means the start stops with the module named (exit 2), never a silent kernel."""
    r = start("--distribution", str(DISTRIBUTION), "--timeout", "90")
    assert r.returncode == 2
    assert "genomics" in (r.stdout + r.stderr)


def test_the_catalogue_shows_nothing_of_banking():
    """Catalogue leak test (i9e): with the kernel and this module alone, the BI catalogue, Homes, commands (mnemonics), UI kit, lake tables, GenUI
    fragments and the console's facts name no identity word of the finance application (the framework's one reviewed word list, shipped in the SDK
    harness as leak-words.json). Menus, Help and lenses are read through /api/v1/me/console; the console's own Help index is the console lane's."""
    r = start("--module", str(DMOD), "--distribution", str(DISTRIBUTION), "--expect-module", "genomics", "--only-modules", "--probe-defaults",
              "--leak-class", "identity")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "probed" in r.stdout
