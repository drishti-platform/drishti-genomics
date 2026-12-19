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

"""Drishti Genomics: install the built application into ITS OWN folder, and write its one settings file.

    python3 tools/app.py install --app-home <folder> [--envs <settings folder>] [--engines-build <folder>]

Reads the framework (DRISHTI_FRAMEWORK) and writes only: <app-home>/modules (the genomics .dmod and first-party.yaml), <app-home>/distribution,
<app-home>/engines (engine-genomics-workbench-<version>.jar, from --engines-build or DRISHTI_ENGINES_BUILD, the folder drishti-platform-engines built it in),
<app-home>/console-plugins (the console part), and <settings folder>/genomics.ini (--envs, else DRISHTI_ENVS): the distribution and the whole
lists of module and engine folders, the framework's first. It never writes the framework folder, base.ini or secrets.ini. Build first (Maven,
docs/DEPLOYMENT_GUIDE.md section 3). Then start it: python tools/drishti.py --app genomics start server (DRISHTI_ENVS names the settings folder).
Removing Genomics is deleting its folder and genomics.ini."""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fw as _fw  # noqa: E402

APP = "genomics"
DMODS = ROOT / "java" / "genomics" / "target" / "dmod"
DISTRIBUTION = ROOT / "distribution" / "drishti.genomics.yaml"
PLUGIN_SRC = ROOT / "console"


def die(msg: str):
    sys.exit(f"[app] {msg}")


def say(msg: str) -> None:
    print(f"[app] {msg}", flush=True)


def app_home(given: str | None, framework: Path) -> Path:
    """The application's folder: absolute, not this repository and not the framework or inside it."""
    given = (given or os.environ.get("DRISHTI_APP_HOME") or "").strip()
    if not given:
        die("name the application's folder: --app-home <folder> or DRISHTI_APP_HOME (an absolute folder the install writes)")
    folder = Path(given).expanduser()
    if not folder.is_absolute():
        die(f"--app-home {given} is not an absolute path: name the folder in full")
    folder = folder.resolve()
    if folder == ROOT or (ROOT in folder.parents and not folder.is_relative_to(ROOT / "target")):
        die(f"--app-home {folder} is inside this repository ({ROOT}): name another folder (or one under target/)")
    if folder == framework or framework in folder.parents:
        die(f"--app-home {folder} is the framework folder or inside it: the framework is read only to an application's install")
    return folder


def revision() -> str:
    m = re.search(r"-Drevision=(\S+)", (ROOT / ".mvn" / "maven.config").read_text(encoding="utf-8"))
    return m.group(1) if m else die(".mvn/maven.config names no -Drevision")


def engine_version() -> str:
    m = re.search(r"<drishti\.engines\.version>([^<]+)</drishti\.engines\.version>", (ROOT / "pom.xml").read_text(encoding="utf-8"))
    return m.group(1).strip() if m else die("pom.xml names no drishti.engines.version")


def install(a) -> int:
    fw = _fw.framework()
    folder = app_home(a.app_home, fw)
    sys.path.insert(0, str(fw / "tools"))
    try:
        import sdkwheel  # noqa: F401  (the framework's pinned Drishti API wheel on the path; DRISHTI_API_HOME for development)
        from drishti_sdk import settings as layers
    except ImportError as e:
        die(f"the framework {fw} gives no drishti_sdk ({e}): use a framework revision with tools/sdkwheel.py and its pinned wheel")
    envs = Path(a.envs).expanduser() if a.envs else layers.envs_dir()
    if not sorted(DMODS.glob("genomics-*.dmod")):
        die(f"no genomics package in {DMODS}: build it first (mvn -s <framework>/sdk/settings.xml -Ddrishti.home=<framework> clean verify)")
    jar = fw / "lib" / f"drishti-server-{revision()}-exec.jar"
    if not jar.is_file():
        die(f"no {jar.name} in {fw / 'lib'}: the framework must be built at revision {revision()}")
    built = (a.engines_build or os.environ.get("DRISHTI_ENGINES_BUILD") or "").strip()
    if not built:
        die("name the folder the engine jar was built in: --engines-build or DRISHTI_ENGINES_BUILD")
    engine_jar = Path(built).expanduser() / f"engine-genomics-workbench-{engine_version()}.jar"
    if not engine_jar.is_file():
        die(f"{engine_jar} is not there: build drishti-platform-engines at the pin (drishti.engines.version of pom.xml)")
    java = os.environ.get("DRISHTI_JAVA") or shutil.which("java") or die("no java on the PATH (or DRISHTI_JAVA)")
    cmd = [java, "-jar", str(jar), "module", "install", str(DMODS), "--into", str(folder / "modules"), "--only", "genomics"]
    say(" ".join(cmd[3:]))
    if subprocess.run(cmd, env={**os.environ, "DRISHTI_HOME": str(fw)}).returncode:
        return 1
    (folder / "distribution").mkdir(parents=True, exist_ok=True)
    shutil.copy2(DISTRIBUTION, folder / "distribution" / DISTRIBUTION.name)
    (folder / "engines").mkdir(parents=True, exist_ok=True)
    for old in (folder / "engines").glob("engine-genomics-workbench-*.jar"):
        old.unlink()
    part = folder / "engines" / (engine_jar.name + ".part")
    shutil.copy2(engine_jar, part)
    part.replace(folder / "engines" / engine_jar.name)
    plugins = Path(a.console_plugins).expanduser().resolve() if a.console_plugins else folder / "console-plugins"
    if (PLUGIN_SRC / "plugin.yaml").is_file():
        target = plugins / APP
        if target.exists():
            shutil.rmtree(target)
        plugins.mkdir(parents=True, exist_ok=True)
        shutil.copytree(PLUGIN_SRC, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        say(f"console part in {target}: name {plugins} in the console's setting plugins.dirs")
    ini = layers.write_app(APP, {"drishti.distribution": str(folder / "distribution" / DISTRIBUTION.name),
                                 "drishti.distributions-dir": str(folder / "distribution"),
                                 "drishti.modules.home": f"{fw / 'modules'},{folder / 'modules'}",
                                 "drishti.engine-lib.path": f"{fw / 'lib' / 'engines'},{folder / 'engines'}"}, envs=envs, modules=[APP])
    say(f"settings written: {ini}   (start with: python tools/drishti.py --app {APP} start server; DRISHTI_ENVS={envs})")
    return 0


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("install")
    i.add_argument("--app-home", help="the application's folder (else DRISHTI_APP_HOME)")
    i.add_argument("--envs", help="the settings folder genomics.ini is written into (else DRISHTI_ENVS)")
    i.add_argument("--engines-build", help="the folder holding engine-genomics-workbench-<version>.jar (else DRISHTI_ENGINES_BUILD)")
    i.add_argument("--console-plugins", help="the console plugin folder (default <app-home>/console-plugins)")
    return p


def main(argv: list[str] | None = None) -> int:
    a = parser().parse_args(argv)
    return {"install": install}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
