# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""Runs a framework tool or Maven for this module, from the framework install named by the environment variable DRISHTI_FRAMEWORK.

    python tools/fw.py drishti module verify --manifest-only .      the framework's tools/drishti.py with these arguments
    python tools/fw.py mvn clean verify                             Maven with the framework's SDK settings and drishti.home

The IDE launchers (run-configs/) call this script because IntelliJ and PyCharm do not expand environment variables in a run configuration:
no machine path is written in them. Maven's local repository is DRISHTI_LOCAL_MAVEN_REPO (a folder of your own; never the user's default
.m2). Without DRISHTI_FRAMEWORK the folder is DRISHTI_HOME, as the deployment guide sets it. Neither set, or not a framework install: the
script stops and says so."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path


def framework() -> Path:
    """The framework install: DRISHTI_FRAMEWORK, else DRISHTI_HOME (absolute), holding tools/drishti.py and sdk/settings.xml; else a clear stop."""
    name = "DRISHTI_FRAMEWORK" if os.environ.get("DRISHTI_FRAMEWORK", "").strip() else "DRISHTI_HOME"
    given = os.environ.get(name, "").strip()
    if not given:
        raise SystemExit("DRISHTI_FRAMEWORK is not set, nor DRISHTI_HOME: set one to the folder of the framework install (docs/IDE_GUIDE.md section 2), "
                         "then start the IDE or this terminal again")
    fw = Path(given).expanduser()
    if not fw.is_absolute() or not (fw / "tools" / "drishti.py").is_file():
        raise SystemExit(f"{name}={given} is not an absolute path of a framework install (no tools/drishti.py there)")
    return fw


def command(argv: list[str], env: dict[str, str] | None = None) -> list[str]:
    """The command line for ``drishti ARGS...`` or ``mvn ARGS...``."""
    env = os.environ if env is None else env
    if not argv or argv[0] not in ("drishti", "mvn"):
        raise SystemExit(__doc__)
    fw = framework()
    if argv[0] == "drishti":
        return [sys.executable, str(fw / "tools" / "drishti.py"), *argv[1:]]
    mvn = shutil.which("mvn") or shutil.which("mvn.cmd")
    if mvn is None:
        raise SystemExit("mvn is not on the PATH: install Maven 3.9+ and a JDK 25 (docs/IDE_GUIDE.md section 2)")
    cmd = [mvn, "-s", str(fw / "sdk" / "settings.xml"), f"-Ddrishti.home={fw}"]
    repo = env.get("DRISHTI_LOCAL_MAVEN_REPO", "").strip()
    if repo:
        cmd.append(f"-Dmaven.repo.local={repo}")
    return cmd + argv[1:]


def main(argv: list[str]) -> int:
    return subprocess.call(command(argv))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
