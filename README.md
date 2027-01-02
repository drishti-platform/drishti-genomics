<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/drishti_genomics-mark-on-dark.svg">
  <img src="docs/brand/drishti_genomics-mark-on-light.svg" alt="Drishti Genomics mark: the Drishti orbit with the Genomics satellite" width="96">
</picture></p>

# Drishti Genomics

> Part of **Drishti 2027.1**, limited availability (internal and partner sites): [release page](https://github.com/drishti-platform/drishti-platform/releases) · [known limitations](https://github.com/drishti-platform/drishti/blob/main/docs/KNOWN_LIMITATIONS.md). A **sample**: it runs on invented data and carries no support promise.

A domain application for the Drishti platform: variants, genes, samples and cohorts, a cohort showcase (a linked board with association, Manhattan, oncoprint and sample-map views) and a
protein workbench (deep-mutational-scan, backbone and landscape views, designs), on the one Drishti framework (one server, one console). Genomics and Banking never mix in one install. Delta Lake stays the common data layer, and
every number is computed on the server.

It is a module (`module.yaml`, id `genomics`) with its lake, feed and engine definitions, packs, pages, Elements visuals, Help, guides and sample generator, one engine of the platform engines
(the genomics workbench), and one distribution file (`distribution/drishti.genomics.yaml`). Dependencies run one way: this repository needs the framework (a pinned release of the kernel API and the
Module SDK); the framework knows nothing of it.

## Version 0.2.4

Drishti Genomics 0.2.4 (Drishti s16) is for Drishti framework 2.9.11.i16 (`v2.9.11.i_16`), with Drishti Elements 5.3.0, the module parent POM of Drishti API 1.4.0 and Drishti Engines 0.7.2.
On a clean install, `python tools/drishti.py lake demo --add-testdata genomics` (in the framework) builds this module's lakes with the framework's demo data.

## What is in it

| Part | What |
|---|---|
| Kinds and packs | `variant`, `sample`, `gene`, `cohort` (pack `genomics`); the showcase's study, call, association and pathway kinds (pack `genomics-showcase`); protein, residue, contact, scan score and design kinds (pack `protein-engineering`). A contract per kind, a Bring your data page per kind |
| Functions | `VARIANT <id>`, `GENE <symbol>`, `COHORT <id>`, `GWAS <trait>`, `PROTEIN <gene>`, `DESIGNS <gene>` on the command line; the API under `/api/v1/genomics/` |
| Pages | under `/m/genomics/`: variants, genes (with the lollipop), cohorts, the showcase and the protein workbench with its guided mode |
| Visuals | the Elements library `drishti-genomics`: lollipop, Manhattan, oncoprint and the protein views, glue over the chart library |
| Loader | `tools/genomics_run.py`: VCF (`.vcf`, `.vcf.gz`) and gene, sample and cohort tables into the lake `genomicslake`; ClinVar and Ensembl feeds |
| Samples | `tools/make_samples.py` writes synthetic files into `data/samples/`; every sample and variant shipped is synthetic |

## Compatibility

| Needs | Where the pin is |
|---|---|
| Drishti framework | the `-Drevision=` line of `.mvn/maven.config` |
| Drishti Platform Engines | `drishti.engines.version` in `pom.xml` (the genomics workbench engine) |
| Drishti Elements | `elements:` in `module.yaml` |

The versions that go together are in the index repository's [COMPATIBILITY.md](https://github.com/drishti-platform/drishti-platform/blob/main/COMPATIBILITY.md). The version of this application is the `version:` of `module.yaml`; the index repository
(`platform.yaml`, `applications:`) names which framework tag and which tag of this repository make a release (`python make_bundle.py --application drishti.genomics`). History: [CHANGELOG.md](CHANGELOG.md), [RELEASE_NOTES.md](RELEASE_NOTES.md).

## Install, build, run, test

You need a built framework folder at the revision named in `.mvn/maven.config` (the framework's `python tools/drishti.py build jar` and `build sdk --framework` make `<home>/lib` and `<home>/sdk`), the JDK and Maven it names, and Python 3.11 or newer. Nothing is installed for you.

```
export DRISHTI_FRAMEWORK=<a framework install> DRISHTI_HOME=$DRISHTI_FRAMEWORK DRISHTI_LOCAL_MAVEN_REPO=<a folder of your own>
mvn -s $DRISHTI_HOME/sdk/settings.xml -Dmaven.repo.local=$DRISHTI_LOCAL_MAVEN_REPO -Ddrishti.home=$DRISHTI_HOME clean verify     # build, test and pack the module, run the conformance checks
python3 tools/app.py install --app-home <folder> --engines-build <folder>                                                    # into the application's own folder
python3 tools/drishti.py --app genomics start server        # in <framework>; then: start console   (DRISHTI_ENVS names the settings folder)
python3 -m pytest -q tests/test_start.py                    # the start test through the SDK harness
```

> **What the install touches.** `tools/app.py install` writes the application's own folder (`modules/`, `distribution/`, `engines/`, `console-plugins/`) and one file of the settings folder (`DRISHTI_ENVS`), `genomics.ini`. The
> framework install, `base.ini` and `secrets.ini` are never written. Removing the application is deleting its folder and `genomics.ini`.

To load your own files: `python3 tools/genomics_run.py --dry-run <files>` reads and checks, then run it without `--dry-run`. The suites, what each proves and what green looks like: [docs/QA_GUIDE.md](docs/QA_GUIDE.md).

## Layout

| Path | What |
|---|---|
| `module.yaml`, `java/genomics/` | the manifest and the module's code (kernel API only), built by `drishti-module-parent` |
| `packs/`, `data/` | the module's three packs and its sample files and data needs |
| `console/`, `elements/` | the pages (format 2) and the visuals |
| `lakes/`, `feeds/`, `engines/`, `homes/`, `lenses/` | the lake, the feeds (ClinVar, Ensembl), the engine definitions, the genomicist's Home, the Research lens |
| `distribution/` | `drishti.genomics.yaml`: brand, Research lens, Home roles |
| `tools/` | `app.py` (the installer), `fw.py` (the framework locator the IDE launchers call), `genomics_run.py` (the loader CLI), `make_samples.py`, the generators (`packgen/`), `settings_reference.py`, the doc guards |
| `testdata/` | committed synthetic data |
| `tests/` | the start test, install and start tests and table tests (`tests/tools`), loader tests, console and browser tests, the panel tests (`tests/it`), and the tests moved from the framework (`tests/framework`) |
| `run-configs/`, `drishti-genomics.code-workspace` | the IDE launchers: IntelliJ and PyCharm run configurations, the VS Code workspace |
| `docs/` | Help (`help.yaml`), the guide, the Bring your data pages, the data contracts, the loader pages and the guides below |

## Guides

| Guide | What it covers |
|---|---|
| [Deployment](docs/DEPLOYMENT_GUIDE.md) | install into a Drishti install, configure, verify, load data, run as a service, upgrade, roll back; Linux, Windows and macOS |
| [Windows walkthrough](docs/WINDOWS_DEPLOYMENT.md) | numbered, PowerShell only, no `.exe` |
| [QA](docs/QA_GUIDE.md) | the suites, what green looks like, the manual checks |
| [IDE](docs/IDE_GUIDE.md) | IntelliJ IDEA, PyCharm and VS Code, with the launchers in `run-configs/` and `drishti-genomics.code-workspace` |
| [Using it](docs/guide.md) | the guide and tutorial of the module |
| [Settings](docs/SETTINGS.md) | every setting of the application (generated by `tools/settings_reference.py`) |

```
python3 tools/check_docs.py                    # links, copyright headers, documentation rot
python3 tools/settings_reference.py --check    # fails when docs/SETTINGS.md is stale
```
