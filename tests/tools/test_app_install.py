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

"""`tools/app.py install` writes the application's own folder and <settings folder>/genomics.ini, and nothing of the framework (module model MM04).
The framework is a stand-in folder made read-only; the Java packer is replaced by a function that copies the package, so no JVM starts."""
import os
import shutil
import stat
import re
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import app  # noqa: E402
import fw  # noqa: E402

REAL = fw.framework() if os.environ.get("DRISHTI_FRAMEWORK") else None
EXTRA = "tools/drishti.py"

def _needs(real) -> tuple[str, ...]:
    """The framework files the install reads: the pinned Drishti API wheel (tools/sdkwheel.py, its pin and the wheel the pin names), and tools/drishti.py."""
    pin = real / "lib" / "api-wheel.pin" if real else None
    version = re.search(r"^version=(\S+)", pin.read_text(encoding="utf-8"), re.M) if pin and pin.is_file() else None
    wheel = f"lib/wheels/drishti_client-{version.group(1)}-py3-none-any.whl" if version else "lib/wheels/drishti_client-(no pin)"
    return ("tools/sdkwheel.py", "tools/wheelpin.py", "lib/api-wheel.pin", wheel, EXTRA)

NEEDS = _needs(REAL)
pytestmark = pytest.mark.skipif(REAL is None or not all((REAL / n).is_file() for n in NEEDS),
                                reason="needs DRISHTI_FRAMEWORK: a framework revision with tools/sdkwheel.py and its pinned wheel in lib/wheels")


def snapshot(folder: Path):
    return sorted((str(p.relative_to(folder)), p.stat().st_mtime_ns, p.stat().st_size) for p in folder.rglob("*"))


@pytest.fixture
def s(tmp_path, monkeypatch):
    framework = tmp_path / "framework"
    for n in NEEDS:
        (framework / n).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REAL / n, framework / n)
    (framework / "lib" / "engines").mkdir(parents=True)
    (framework / "modules").mkdir()
    (framework / "lib" / f"drishti-server-{app.revision()}-exec.jar").write_bytes(b"jar")
    envs = tmp_path / "envs"
    envs.mkdir()
    (envs / "base.ini").write_text("drishti.data.dir=/d\n", encoding="utf-8")
    (envs / "secrets.ini").write_text("[db.store]\npassword=s\n", encoding="utf-8")
    built = tmp_path / "engines-build"
    built.mkdir()
    (built / f"engine-genomics-workbench-{app.engine_version()}.jar").write_bytes(b"e")
    dmods = tmp_path / "dmod"
    dmods.mkdir()
    (dmods / "genomics-0.1.4.dmod").write_bytes(b"d")
    monkeypatch.setattr(app, "DMODS", dmods)

    def packer(cmd, env=None):
        modules = Path(cmd[cmd.index("--into") + 1])
        modules.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dmods / "genomics-0.1.4.dmod", modules / "genomics-0.1.4.dmod")
        (modules / "first-party.yaml").write_text("first-party: []\n", encoding="utf-8")
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(app.subprocess, "run", packer)
    monkeypatch.setattr(app.shutil, "which", lambda n: "/usr/bin/java")
    monkeypatch.setenv("DRISHTI_FRAMEWORK", str(framework))
    monkeypatch.delenv("DRISHTI_ENVS", raising=False)
    for p in [framework, *framework.rglob("*")]:
        p.chmod(p.stat().st_mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
    yield SimpleNamespace(fw=framework, envs=envs, built=built, tmp=tmp_path)
    for p in [framework, *framework.rglob("*")]:
        p.chmod(p.stat().st_mode | stat.S_IWUSR)


def ns(s, home, **more):
    return SimpleNamespace(app_home=str(home), envs=str(s.envs), engines_build=str(s.built), console_plugins=None, **more)


@pytest.mark.skipif(hasattr(os, "geteuid") and os.geteuid() == 0, reason="root ignores read-only folders")
def test_install_writes_only_the_application_folder_and_its_ini(s):
    home = s.tmp / "genomics-app"
    before_fw, before_envs = snapshot(s.fw), {f.name: f.read_bytes() for f in s.envs.iterdir()}
    assert app.install(ns(s, home)) == 0
    assert snapshot(s.fw) == before_fw
    assert {f.name: f.read_bytes() for f in s.envs.iterdir() if f.name != "genomics.ini"} == before_envs
    assert (home / "modules" / "genomics-0.1.4.dmod").is_file() and (home / "distribution" / "drishti.genomics.yaml").is_file()
    assert (home / "engines" / f"engine-genomics-workbench-{app.engine_version()}.jar").is_file()
    from drishti_sdk import settings as sdk_settings                 # the install put the framework's pinned SDK on the path
    keys = sdk_settings.read(s.envs / "genomics.ini")
    assert keys["drishti.distributions-dir"] == str(home / "distribution")
    assert keys["drishti.modules.home"] == f"{s.fw / 'modules'},{home / 'modules'}"
    assert keys["drishti.engine-lib.path"] == f"{s.fw / 'lib' / 'engines'},{home / 'engines'}"
    assert [f.name for f in sdk_settings.layered("genomics", envs=s.envs)] == ["base.ini", "genomics.ini", "secrets.ini"]


def test_install_refuses_the_wrong_folders_in_words(s):
    for bad, words in ((s.fw / "g", "framework folder"), (ROOT / "x", "inside this repository"), (Path("rel"), "absolute")):
        with pytest.raises(SystemExit) as e:
            app.install(ns(s, bad))
        assert words in str(e.value)
    assert not (s.envs / "genomics.ini").exists()
