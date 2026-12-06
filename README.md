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
| `tools/` | the sample generator and loader CLI; `testdata/` the committed synthetic data |
| `tests/` | the start test (`tests/test_start.py`), and the tests moved from the framework (see `MIGRATION.md`) |

## Install, build, run, test

Version 0.1.0, for Drishti framework i9e (`v2.9.11.i_9e`). You need a built framework folder at the revision named in `.mvn/maven.config`
(`python tools/drishti.py build jar` and `build sdk --framework` make `<home>/lib` and `<home>/sdk`), the JDK and Maven it names, and Python 3.

```
DRISHTI_HOME=<a framework install>
DRISHTI_HOME=$DRISHTI_HOME mvn -s $DRISHTI_HOME/sdk/settings.xml -Dmaven.repo.local=<repo> -Ddrishti.home=$DRISHTI_HOME verify     # build and test the module
DRISHTI_HOME=$DRISHTI_HOME python3 -m pytest -q tests/test_start.py                                    # the start test through the SDK harness
```

**Guides.** [Deployment](docs/DEPLOYMENT_GUIDE.md) (install into a Drishti install, verify, upgrade, roll back, Linux, Windows and macOS),
[QA](docs/QA_GUIDE.md) (the suites, what green looks like, the manual checks), [IDE](docs/IDE_GUIDE.md) (IntelliJ IDEA, PyCharm and VS Code, with the launchers in
`run-configs/` and `drishti-genomics.code-workspace`); each also as a PDF beside it.

> **What the install touches.** It places **only packaged artefacts** into the framework install's plug-in slots: the `.dmod` into `modules/` and the
> engine jar into `lib/engines/`. Nothing else of the framework install is changed (`drishti.py module install` also writes `modules/first-party.yaml`;
> a plain copy leaves it). The console part is read from the application's own folder: name it in the console's `plugins.dirs` (a list),
> `--console-plugins <app folder>`. In i9f the application gets its own folders and never touches the framework install.

To run it: place the packed module (`module.yaml` and its `.dmod`, packed against the install's exec jar) in `<home>/modules`, place
`engine-genomics-workbench-<version>.jar` in `<home>/lib/engines` (the pin is `drishti.engines.version` in `pom.xml`), select
`distribution/drishti.genomics.yaml` and start the framework (`python tools/drishti.py start server`, `start console`). **Genomics and Banking never
mix in one install.** To load your own files: `python3 tools/genomics_run.py --dry-run` (VCF, gene, sample and cohort tables).
Every sample and variant shipped is synthetic.

The framework version is `.mvn/maven.config` (`-Drevision`); the index repository (`drishti-platform`, `platform.yaml` `applications:`) names
which framework tag and which tag of this repository make a release: `python make_bundle.py --application drishti.genomics`. What changed:
[CHANGELOG.md](CHANGELOG.md), [RELEASE_NOTES.md](RELEASE_NOTES.md).
