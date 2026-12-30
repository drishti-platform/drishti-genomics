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
"""The genomics screens answer from the lake (no browser): the module's console pages draw what the module's REST API returns (rows from the
lake's tables, read through the genomics pack's connector), name no VCF folder or file, and the module's pack, the lake file and the demo data agree
on the same four tables."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT                                   # this repository is the module


def test_the_pages_draw_the_modules_api_and_name_no_vcf_file_or_folder():
    pages = [p for p in (MODULE / "console").rglob("*") if p.is_file() and p.suffix in (".html", ".js", ".yaml")]
    assert pages
    for p in pages:
        text = p.read_text(encoding="utf-8")
        assert "modules/genomics/vcf" not in text and ".vcf" not in text.replace("VCF", ""), p.relative_to(ROOT)
    js = (MODULE / "console" / "static" / "js" / "drishti_genomics-pages.js").read_text(encoding="utf-8")
    assert "/api/v1/genomics" in js and "fetch(" in js
    assert 'data-genomics-api="{{ api(' in (MODULE / "console" / "pages" / "explorer.html").read_text(encoding="utf-8")


def test_the_modules_docs_say_the_files_go_through_the_loader_into_the_lake():
    guide = (MODULE / "docs" / "guide.md").read_text(encoding="utf-8")
    assert "genomics loader" in guide and "genomicslake" in guide and "modules/genomics/vcf" not in guide
    load = (ROOT / "docs" / "guides" / "loads" / "load-genomics-files.md").read_text(encoding="utf-8")
    assert "opens no VCF file" in load and "modules/genomics/vcf" not in load and "--no-module" not in load


def test_the_pack_the_lake_file_and_the_demo_data_name_the_same_tables():
    pack = yaml.safe_load((MODULE / "packs" / "genomics" / "pack.yaml").read_text(encoding="utf-8"))
    lake = yaml.safe_load((ROOT / "lakes" / "genomicslake.yaml").read_text(encoding="utf-8"))
    tables = pack["connectors"]["genomics-store"]["settings"]["lake-tables"].split(",")
    assert tables == [f"genomics.{k}" for k in ("variant", "sample", "gene", "cohort")] and set(tables) <= set(lake["tables"])
    for kind in ("variant", "sample", "gene"):
        assert list((ROOT / "testdata" / "genomics" / kind).glob(f"{kind}.*.jsonl.gz")), kind
    assert not list(MODULE.rglob("VcfConnector*")) and not re.search(r"genomics-vcf", (MODULE / "module.yaml").read_text(encoding="utf-8"))


# --- test tags (tools/test_tags.py) ---
def test_lake_demo_with_the_modules_test_data_builds_genomicslake_and_the_showcase_on_a_clean_data_folder(tmp_path):
    """What the guide says (docs/guide.md, Load the data): `drishti.py lake demo --add-testdata genomics` builds the framework's demo data and
    this module's own lakes, genomicslake (variant, sample, gene) and genomics-showcase, on a data folder that holds nothing yet: the
    module's test data is merged with the framework's (never replacing it), and its packs and lake files are found beside it."""
    import os
    import subprocess
    import sys
    fw = Path(os.environ.get("DRISHTI_FRAMEWORK") or os.environ.get("DRISHTI_HOME") or "")
    if not (fw / "tools" / "drishti.py").is_file() or not sorted((fw / "lib").glob("drishti-server-*-exec.jar")):
        pytest.skip("needs DRISHTI_FRAMEWORK, a framework checkout with its server jar (python tools/drishti.py build jar)")
    data = tmp_path / "data"
    java = os.environ.get("DRISHTI_JAVA_HOME") or os.environ.get("JAVA_HOME") or ""
    ini = tmp_path / "clean.ini"
    ini.write_text(f"[drishti]\ndrishti.home = {fw}\ndrishti.data.dir = {data}\n" + (f"drishti.java.home = {java}\n" if java else ""), encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k not in ("DRISHTI_MODULES_HOME", "DRISHTI_DATA_DIR", "LAKE_LAKES_DIR", "DRISHTI_DELTA_ROOT")}
    cmd = [sys.executable, str(fw / "tools" / "drishti.py"), "--settings", str(ini), "lake", "demo", "--add-testdata", str(ROOT / "testdata"),
           "--only", "genomics/,genomics-showcase/pathway-gene", "--engine", "deltalake", "--as-of", "data", "--no-signal",
           "--connectors-dir", str(tmp_path / "connectors")]
    r = subprocess.run(cmd, cwd=fw, env=env, capture_output=True, text=True, timeout=900)
    said = (r.stdout + r.stderr)[-1500:]
    assert r.returncode == 0, said
    for kind in ("variant", "sample", "gene"):
        assert (data / "delta" / "genomicslake" / "genomics" / kind / "_delta_log").is_dir(), said
    assert (data / "delta" / "genomics-showcase" / "genomics-showcase" / "pathway-gene" / "_delta_log").is_dir(), said
    assert not (data / "build").exists(), "the joined lake folder of the build is removed at its end"


def test_every_dataset_names_the_lake_its_connector_reads():
    """Merged with the framework's test data, a dataset goes to the lake its pack's connector reads (genomicslake, genomics-showcase), never
    to the framework's demo lake."""
    doc = yaml.safe_load((ROOT / "testdata" / "testdata.yaml").read_text(encoding="utf-8"))
    for ds in doc["datasets"]:
        pack = yaml.safe_load((MODULE / "packs" / ds["pack"] / "pack.yaml").read_text(encoding="utf-8"))
        assert ds.get("lake") == pack["connectors"][ds["connector"]]["settings"]["lake"], ds["folder"]


import pytest as _tag_pytest  # noqa: E402
_TAGGED = ['module', 'module_genomics']
_mine = globals().get('pytestmark', [])
pytestmark = [*(_mine if isinstance(_mine, (list, tuple)) else [_mine]), *(getattr(_tag_pytest.mark, _t) for _t in _TAGGED)]
