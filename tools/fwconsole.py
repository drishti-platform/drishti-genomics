# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""The framework console's test harness, for this application's console and browser tests: the console package (``core``), its test helpers
(page walk, the browser fixtures, the recorded server answers) and its conftest (the ``client`` fixture, the fake backend), taken from a
framework install or checkout named by DRISHTI_FRAMEWORK (or DRISHTI_HOME). Nothing of the framework is copied here. Without one the tests
that need it are not collected (conftest.py's ``collect_ignore``); with one, ``tests/console/conftest.py`` and ``tests/framework/conftest.py`` load its
conftest as theirs."""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

#: the variables a console conftest scrubs (testenv.scrub) that this application's own tests read at import: kept
_KEEP = ("DRISHTI_HOME", "DRISHTI_FRAMEWORK", "DRISHTI_PYTHON", "DRISHTI_LOCAL_MAVEN_REPO", "DRISHTI_RISK_HOME", "DRISHTI_ENGINES_HOME",
         "DRISHTI_TOOLS_HOME", "DRISHTI_ENGINE_REPO", "DRISHTI_LAKE_CACHE", "DRISHTI_ENGINES_BUILD")


def framework() -> Path | None:
    fw = os.environ.get("DRISHTI_FRAMEWORK") or os.environ.get("DRISHTI_HOME")
    return Path(fw) if fw else None


def console_tests() -> Path | None:
    fw = framework()
    d = fw / "drishti-console" / "tests" if fw else None
    return d if d is not None and (d / "conftest.py").is_file() and (fw / "drishti-console" / "core").is_dir() else None


def load():
    """The framework console's conftest as a module (loaded once, as ``drishti_console_conftest``)."""
    if "drishti_console_conftest" in sys.modules:
        return sys.modules["drishti_console_conftest"]
    d = console_tests()
    if d is None:
        raise RuntimeError("no framework console tests: set DRISHTI_FRAMEWORK to a framework checkout")
    kept = {k: os.environ[k] for k in _KEEP if k in os.environ}
    for p in (d.parent, d):
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))
    spec = importlib.util.spec_from_file_location("drishti_console_conftest", d / "conftest.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["drishti_console_conftest"] = mod
    spec.loader.exec_module(mod)
    os.environ.update(kept)
    return mod


def export(into: dict) -> None:
    """Make the framework conftest's fixtures and hooks this conftest's own: ``fwconsole.export(globals())``."""
    into.update({k: v for k, v in vars(load()).items() if not k.startswith("__")})
