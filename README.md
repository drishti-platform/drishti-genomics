<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/drishti_genomics-mark-on-dark.svg">
  <img src="docs/brand/drishti_genomics-mark-on-light.svg" alt="Drishti Genomics mark: the Drishti orbit with the Genomics satellite" width="96">
</picture></p>

# Drishti Genomics

A domain application for Drishti: variants, genes, samples and cohorts, the cohort showcase and the protein workbench, on the one Drishti
framework (one server, one console). It is a module (`module.yaml`) with its engine file, lake and feed definitions, pages, Elements visual,
Help, guides and sample generator, and one distribution file (`distribution/drishti.genomics.yaml`). Genomics and banking never mix in one
install. Delta Lake stays the common data layer.

Dependencies run one way: this repository needs the framework (a pinned release of the kernel API and the SDK); the framework knows nothing of it.

## Layout

| Path | What |
|---|---|
| `module.yaml`, `java/genomics/` | the manifest and the module's code (kernel API only), built by `drishti-module-parent` |
| `packs/`, `data/` | the module's three packs and its sample files |
| `console/`, `elements/` | the pages (format 2) and the variant lollipop visual |
| `lakes/`, `feeds/`, `engines/`, `homes/`, `lenses/` | lake, feed (ClinVar, Ensembl) and engine definitions, the genomicist's Home, the Research lens |
| `docs/` | Help (`help.yaml`), the guide, the loader pages and data contracts: all genomics Help is here and reaches the framework's Help through the module |
| `distribution/` | `drishti.genomics.yaml`, the application's distribution file (brand, Research lens, Home roles) |
| `tools/` | the sample generator and loader CLI; `testdata/` the committed synthetic data |
| `tests/` | the start test (`tests/test_start.py`), and the tests moved from the framework (see `MIGRATION.md`) |

## Build and test

```
DRISHTI_HOME=<a framework install>                      # python tools/drishti.py build sdk made <home>/sdk
mvn -s $DRISHTI_HOME/sdk/settings.xml -Dmaven.repo.local=<repo> -Ddrishti.home=$DRISHTI_HOME verify
DRISHTI_HOME=$DRISHTI_HOME python3 -m pytest -q tests/test_start.py
```

The framework version is `.mvn/maven.config` (`-Drevision`); the index repository (`drishti-platform`, `platform.yaml` `applications:`) names
which framework tag and which tag of this repository make a release: `python make_bundle.py --application drishti.genomics`.
