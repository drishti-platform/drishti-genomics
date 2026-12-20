# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""tools/fw.py: the IDE launchers' one door to the framework install named by DRISHTI_FRAMEWORK."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fw  # noqa: E402


def test_unset_framework_stops_with_a_clear_message(monkeypatch):
    monkeypatch.delenv("DRISHTI_FRAMEWORK", raising=False)
    monkeypatch.delenv("DRISHTI_HOME", raising=False)
    with pytest.raises(SystemExit, match="DRISHTI_FRAMEWORK is not set"):
        fw.command(["drishti", "doctor"])


def test_a_folder_that_is_not_a_framework_is_refused(monkeypatch, tmp_path):
    monkeypatch.setenv("DRISHTI_FRAMEWORK", str(tmp_path))
    with pytest.raises(SystemExit, match="not an absolute path of a framework install"):
        fw.command(["drishti", "doctor"])


def test_the_commands_are_built_from_the_variables(monkeypatch, tmp_path):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "drishti.py").write_text("", encoding="utf-8")
    monkeypatch.setenv("DRISHTI_FRAMEWORK", str(tmp_path))
    monkeypatch.setenv("DRISHTI_LOCAL_MAVEN_REPO", str(tmp_path / "m2"))
    assert fw.command(["drishti", "module", "verify"]) == [sys.executable, str(tmp_path / "tools" / "drishti.py"), "module", "verify"]
    monkeypatch.setattr(fw.shutil, "which", lambda name: "/bin/mvn" if name == "mvn" else None)
    cmd = fw.command(["mvn", "clean", "verify"])
    assert cmd[:3] == ["/bin/mvn", "-s", str(tmp_path / "sdk" / "settings.xml")]
    assert f"-Ddrishti.home={tmp_path}" in cmd and f"-Dmaven.repo.local={tmp_path / 'm2'}" in cmd and cmd[-2:] == ["clean", "verify"]


def test_without_drishti_framework_the_folder_is_drishti_home(monkeypatch, tmp_path):
    """The deployment guide sets DRISHTI_HOME only; DRISHTI_FRAMEWORK wins where both are set."""
    for name in ("a", "b"):
        (tmp_path / name / "tools").mkdir(parents=True)
        (tmp_path / name / "tools" / "drishti.py").write_text("", encoding="utf-8")
    monkeypatch.delenv("DRISHTI_FRAMEWORK", raising=False)
    monkeypatch.setenv("DRISHTI_HOME", str(tmp_path / "a"))
    assert fw.framework() == tmp_path / "a"
    monkeypatch.setenv("DRISHTI_FRAMEWORK", str(tmp_path / "b"))
    assert fw.framework() == tmp_path / "b"
    monkeypatch.delenv("DRISHTI_FRAMEWORK", raising=False)
    monkeypatch.setenv("DRISHTI_HOME", str(tmp_path))
    with pytest.raises(SystemExit, match="DRISHTI_HOME=.* is not an absolute path of a framework install"):
        fw.framework()
