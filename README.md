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
| `run-configs/`, `drishti-genomics.code-workspace` | the IDE launchers: IntelliJ and PyCharm run configurations, the VS Code workspace |
| `docs/` | Help (`help.yaml`), the guide, the loader pages and data contracts: all genomics Help is here and reaches the framework's Help through the module |
| `distribution/` | `drishti.genomics.yaml`, the application's distribution file (brand, Research lens, Home roles) |
| `tools/` | the application installer (`app.py`), the framework locator (`fw.py`), the sample generator and loader CLI, the settings reference generator and the doc guards; `testdata/` the committed synthetic data |
| `tests/` | the start test, the install and start tests (`tests/tools`), the loader, console and browser tests, the H2 panel tests (`tests/it`), and the tests moved from the framework (see `MIGRATION.md`) |

## Install, build, run, test

You need a built framework folder at the revision named in `.mvn/maven.config`
(`python tools/drishti.py build jar` and `build sdk --framework` make `<home>/lib` and `<home>/sdk`), the JDK and Maven it names, and Python 3.

```
DRISHTI_HOME=<a framework install>
DRISHTI_HOME=$DRISHTI_HOME mvn -s $DRISHTI_HOME/sdk/settings.xml -Dmaven.repo.local=<repo> -Ddrishti.home=$DRISHTI_HOME verify     # build and test the module
DRISHTI_HOME=$DRISHTI_HOME python3 -m pytest -q tests/test_start.py                                    # the start test through the SDK harness
```

**Guides.** [Deployment](docs/DEPLOYMENT_GUIDE.md) (install into a Drishti install, verify, upgrade, roll back, Linux, Windows and macOS), [the Windows walkthrough](docs/WINDOWS_DEPLOYMENT.md) (numbered, PowerShell only, no `.exe`),
[QA](docs/QA_GUIDE.md) (the suites, what green looks like, the manual checks), [IDE](docs/IDE_GUIDE.md) (IntelliJ IDEA, PyCharm and VS Code, with the launchers in
`run-configs/` and `drishti-genomics.code-workspace`); each also as a PDF beside it.

> **What the install touches.** `python3 tools/app.py install --app-home <folder> --engines-build <folder>` writes the application's own folder (`modules/`,
> `distribution/`, `engines/`, `console-plugins/`) and one file of the settings folder (`DRISHTI_ENVS`), `genomics.ini`. The framework install, `base.ini` and
> `secrets.ini` are never written.

To run it: `python tools/drishti.py --app genomics start server` and `start console` (the framework reads `base.ini`, `genomics.ini`, `secrets.ini`). **Genomics and
Banking never mix in one install.** To load your own files: `python3 tools/genomics_run.py --dry-run` (VCF, gene, sample and cohort tables).
Every sample and variant shipped is synthetic.

## Compatibility

| Needs | Where the pin is |
|---|---|
| Drishti framework | the `-Drevision=` line of `.mvn/maven.config` |
| Drishti Platform Engines | `drishti.engines.version` in `pom.xml` (the genomics workbench engine) |
| Drishti Elements | `elements:` in `module.yaml` |

The versions that go together are in the index repository's [COMPATIBILITY.md](https://github.com/drishti-platform/drishti-platform/blob/main/COMPATIBILITY.md).

The version of this application is the `version:` of `module.yaml`. The index repository (`drishti-platform`, `platform.yaml` `applications:`) names
which framework tag and which tag of this repository make a release: `python make_bundle.py --application drishti.genomics`. History:
[CHANGELOG.md](CHANGELOG.md), [RELEASE_NOTES.md](RELEASE_NOTES.md).
