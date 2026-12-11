# Project Drishti · Any data. Any domain. One grammar.
#
# Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>.
# All rights reserved.
#
# PROPRIETARY AND CONFIDENTIAL.
#
# This file is the confidential and proprietary property of Ashutosh Sinha.
# Unauthorised copying, use, modification, distribution or disclosure of this
# file, via any medium, is strictly prohibited except with the express prior
# written permission of the copyright holder.
#
# See the LICENSE file in the root of this repository for the full terms.

"""SdkBuildsGenomicsTest: this repository builds against a framework install's SDK folder alone, with no kernel source. The application is
copied into a scratch folder and built there with Maven against the SDK's file repository (``<home>/sdk``, which ``python tools/drishti.py
build sdk`` of the framework wrote): its tests run, the .dmod is packed, and the framework's verifier passes the conformance checks on it.
Heavy (one Maven build): one at a time. Needs DRISHTI_HOME (an install with ``sdk/`` and the exec jar in ``lib/``), a JDK and a Maven that can
run offline; DRISHTI_LOCAL_MAVEN_REPO (or the ``-Dmaven.repo.local`` of MAVEN_ARGS) names the local repository, never ~/.m2."""
from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_HOME = os.environ.get("DRISHTI_HOME") or os.environ.get("DRISHTI_FRAMEWORK")
HOME = Path(_HOME) if _HOME else None
VERSION = (ROOT / ".mvn" / "maven.config").read_text(encoding="utf-8").split("-Drevision=")[1].split()[0]


def _exec_jar() -> Path | None:
    jar = HOME / "lib" / f"drishti-server-{VERSION}-exec.jar" if HOME else None
    return jar if jar is not None and jar.is_file() else None


def _local_repository() -> str | None:
    if os.environ.get("DRISHTI_LOCAL_MAVEN_REPO"):
        return os.environ["DRISHTI_LOCAL_MAVEN_REPO"]
    m = re.search(r"-Dmaven\.repo\.local=(\S+)", os.environ.get("MAVEN_ARGS", ""))
    return m.group(1) if m else None


def _java() -> str | None:
    jh = os.environ.get("JAVA_HOME")
    return str(Path(jh) / "bin" / "java") if jh and (Path(jh) / "bin" / "java").is_file() else shutil.which("java")


pytestmark = [pytest.mark.skipif(HOME is None or not (HOME / "sdk" / "settings.xml").is_file() or _exec_jar() is None,
                                 reason="needs DRISHTI_HOME: a framework install with sdk/ and the exec jar in lib/ (build sdk, build jar)"),
              pytest.mark.skipif(not shutil.which("mvn") or _java() is None or _local_repository() is None,
                                 reason="needs mvn and a JDK on the PATH and DRISHTI_LOCAL_MAVEN_REPO (this test never uses ~/.m2)")]


def _no_build_output(src: str, names: list[str]) -> set[str]:
    return {n for n in names if n in ("target", "dist", "build", ".git", "__pycache__")}


def test_the_application_builds_from_the_sdk_folder_alone(tmp_path):
    work = tmp_path / "app"
    shutil.copytree(ROOT, work, ignore=_no_build_output)
    cmd = ["mvn", "-B", "-o", "-s", str(HOME / "sdk" / "settings.xml"), f"-Dmaven.repo.local={_local_repository()}", f"-Ddrishti.home={HOME}",
           "-Ddrishti.python=" + os.environ.get("DRISHTI_PYTHON", shutil.which("python3") or "python3"), "verify"]
    r = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-6000:] + r.stderr[-2000:]
    dmod = work / "java" / "genomics" / "target" / "dmod" / "genomics-0.1.2.dmod"
    assert dmod.is_file()
    ok = subprocess.run([_java(), "-jar", str(_exec_jar()), "module", "verify", str(dmod), "--conformance", "--project", str(work / "java" / "genomics")],
                        capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert re.search(r"all \d+ conformance checks passed", ok.stdout)


# --- test tags (tools/test_tags.py) ---
import pytest as _tag_pytest  # noqa: E402
_TAGGED = ['module', 'module_genomics']
_mine = globals().get('pytestmark', [])
pytestmark = [*(_mine if isinstance(_mine, (list, tuple)) else [_mine]), *(getattr(_tag_pytest.mark, _t) for _t in _TAGGED)]
