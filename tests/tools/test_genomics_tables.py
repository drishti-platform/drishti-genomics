# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""The genomics feeds write the tables the Home reads (moved from the framework's tools/test_table_catalogue.py). They read this repository's
files only: no framework checkout is needed."""
from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]                         # this repository

pytestmark = [pytest.mark.module_genomics]


def test_the_genomics_feeds_write_the_tables_the_home_reads():
    import yaml
    feeds = ROOT / "feeds"
    assert yaml.safe_load((feeds / "clinvar.yaml").read_text(encoding="utf-8"))["datasets"]["variant"]["table"] == "clinvar-variant"
    assert yaml.safe_load((feeds / "ensembl.yaml").read_text(encoding="utf-8"))["datasets"]["gene"]["table"] == "ensembl-gene"



def test_the_homes_feed_kinds_are_kinds_of_the_genomics_pack_routed_to_the_lake_tables_of_the_feeds():
    """GenomicsHome reads the feeds through the kind router, which knows kinds, not table names: each feed kind is declared, contracted,
    routed to the pack's connector and listed in its lake-tables, and the table it reads is the one the feed writes."""
    import yaml
    pack_dir = ROOT / "packs" / "genomics"
    pack = yaml.safe_load((pack_dir / "pack.yaml").read_text(encoding="utf-8"))
    lake = yaml.safe_load((ROOT / "lakes" / "genomicslake.yaml").read_text(encoding="utf-8"))
    tables = lake.get("tables") or lake
    for kind in ("clinvar-variant", "ensembl-gene"):
        assert kind in pack["kinds"] and pack["routes"][kind] == "genomics-feeds" and (pack_dir / "contracts" / f"{kind}.contract.yaml").is_file()
        assert f"genomics.{kind}" in pack["connectors"]["genomics-feeds"]["settings"]["lake-tables"].split(",")
        assert f"genomics.{kind}" in tables


