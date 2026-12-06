# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""Test paths: this application's feeds and loader kit, and the framework's tool folders (DRISHTI_FRAMEWORK, a framework checkout or install:
module_layout, the loader kit's common modules, the feed runner), so a test imports them by name as it did inside the framework."""
from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
_fw = os.environ.get("DRISHTI_FRAMEWORK") or os.environ.get("DRISHTI_HOME")
_paths = [ROOT / "feeds", ROOT / "tools"]
if _fw:
    fw = Path(_fw)
    _paths += [fw / "tools", fw / "tools" / "docs", fw / "tools" / "testdata", fw / "tools" / "launch", fw / "tools" / "loaders" / "common",
               fw / "tools" / "feeds"]
for p in _paths:
    if p.is_dir() and str(p) not in sys.path:
        sys.path.append(str(p))


# The console and browser tests run on the framework console's test harness (tools/fwconsole.py): without a framework checkout they are not collected.
import fwconsole  # noqa: E402

collect_ignore = [] if fwconsole.console_tests() else ["tests/console/test_genomics_module.py", "tests/console/test_genomics_walk_browser.py", "tests/framework"]
