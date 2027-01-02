<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Changelog

## 0.2.4 (unreleased; for Drishti framework i16, `v2.9.11.i_16`)

- **Built for Drishti framework i16 on the Drishti API 1.4.0 and the platform engines 0.7.2.** The pins move; the module is that of 0.2.3.

## 0.2.3 (2027-01-01; for Drishti framework i15, `v2.9.11.i_15`)

- **The guide and the pack READMEs name the command that builds this module's lakes.** `drishti.py lake demo --add-testdata genomics` (framework i15) builds `genomicslake` and `genomics-showcase` with the framework's demo data on a clean install; plain `lake demo` builds the framework's test data alone. Every dataset of `testdata/testdata.yaml` names the lake its pack's connector reads (the showcase and protein-engineering datasets: `genomics-showcase`), and a test builds the lakes on an empty data folder.

## 0.2.2 (2026-12-30; for Drishti framework i14, `v2.9.11.i_14`)

- **Every shipped data contract is checked to parse.** A guard test reads each `*.contract.yaml` of this repository and fails on one that is not
  valid YAML or not a mapping (an unescaped apostrophe in a single-quoted line is enough), before the server would read it as no contract.
- **The fixture's Sutras are written at language level 1.9, and the module declares Elements `>=5.0 <6`.** The Rachana libraries' fragments
  are written for 1.9 and a Sutra uses fragments of its own level or below; nothing else in the eight Sutras changes.
- **Documentation checked against the code.** The loader is run as `tools/genomics_run.py` from this repository; the guide holds the module and its tutorial; one page describes the loader.

## 0.2.1 (2026-12-29; for Drishti framework i13, `v2.9.11.i_13`)

- **Built on Drishti API 1.1.0.** The module's parent pom (`drishti-module-parent`) is the one of the framework's SDK at API 1.1.0, for both the aggregate pom and `java/genomics`. The module's content and engines are unchanged. Install it with a framework of this level.

## 0.2.0 (2026-12-20; for Drishti framework i12, `v2.9.11.i_12`)

- **The tools find the framework by `DRISHTI_HOME` too (fixed).** The deployment guide sets that variable alone, and `tools/app.py install` stopped asking for
  `DRISHTI_FRAMEWORK`. Where both are set, `DRISHTI_FRAMEWORK` wins.
- Java 25 only: the build level is 25 (`maven.compiler.release`, enforcer `[25,26)`, compiler plugin 3.14.1); every mention of Java 21 in guides, scripts and comments is now Java 25; `--enable-native-access=ALL-UNNAMED` in the test JVMs.
- **`tools/app.py` reads the layered settings with the Drishti API's SDK** (`drishti_sdk.settings`, from the framework's pinned wheel
  through its `tools/sdkwheel.py`): the framework's `tools/settings_layers.py` is gone. The install and start tests check the new route
  (`tools/sdkwheel.py`, `tools/wheelpin.py`, `lib/api-wheel.pin` and the pinned wheel). Merges together with drishti's `i12/api-1-0`.
- **SIMM removed (owner decision 2026-12-17).** The recorded bootstrap answer (`tests/console/answers/bootstrap-genomics.json`) no longer lists the SIMM engine, words, menu entries and features, and the finance-page list of the browser walk no longer names `/simm`. Re-record the answer with `ConsoleAnswersRecordTest` once the framework without SIMM is released.

## 0.1.4 (2026-12-15; for Drishti framework i11, `v2.9.11.i_11`)

- **The engines pin follows the i11 framework's (`drishti.engines.version` 0.4.0-SNAPSHOT).** Platform Engines is 0.4.0-SNAPSHOT on i11, so `app.py install` could not find `engine-genomics-workbench-0.3.0.jar`. Held on `wip/i11-engines-pin`: it moves to `main` with the i11 framework pin at release prep (the released pin stays 0.3.0 until then).

- **The module's docs and manifest call it Drishti Genomics** (the owner's name for it), not "the genomics sample".

- **The module design example names `rupaka:`** (the manifest block `bi:` is retired, A1 S5).

- **The integration tests set `drishti.items.governance.imports-dir`** (the item store key; it was `drishti.bi.governance.imports-dir`, A1 S4 sweep).

## 0.1.3 (2026-12-12; for Drishti framework i10b, `v2.9.11.i_10b`)

- **Version 0.1.3 (i10b).** The module requires Elements `>=4.0 <5` (the fine libraries of Elements 4.0.1), builds on Drishti API 0.10.0 and pins Drishti Platform Engines 0.3.0 (`engine-genomics-workbench`); the revision is `2.9.11.i10b`.

- **The documentation guard accepts explicit anchors** (`<a id="...">`, as Banking's does), and the six Bring-your-data guides of the commandless `genomics` pack link their contract files.

- **The genomics pack's contracts are named `<kind>.contract.yaml`** (`packs/genomics/contracts/`: clinvar-variant, cohort, ensembl-gene, gene, sample, variant), as the other two packs' are, so the contract tool sees them; the loader kit, the tests and the guides name the new files.

**Part of Drishti i10b (2026-12-12).** The versions that go together:

| Product | Version | Tag |
|---|---|---|
| Drishti (framework) | i10b | `v2.9.11.i_10b` |
| Drishti API | 0.10.0 | `v0.10.0` |
| Drishti AI | 0.9.0 | `v0.9.0` |
| Drishti Platform Engines | 0.3.0 | `v0.3.0` |
| Rachana | 1.8.0 | `v1.8.0` |
| Drishti Elements | 4.0.1 | `v4.0.1` |
| Drishti Lake | 0.9.6 | `v0.9.6` |
| Drishti Tools | 1.2.0 | `v1.2.0` |
| GenUI sample | 1.3.0 | `v1.3.0` |
| Drishti Rūpaka | 0.10.0 | `v0.10.0` |
| Drishti Banking | 1.2.0 | `v1.2.0` |
| Drishti Risk | 0.2.6 | `v0.2.6` |
| Drishti Genomics | 0.1.3 | `v0.1.3` |

## 0.1.2 (2026-12-11; for Drishti framework i10a, `v2.9.11.i_10a`)

- **Version 0.1.2 (i10a)**, built on the i10a framework. The version is stated in `module.yaml` and the two poms (the package name follows it). `tools/genomics_run.py` finds `genomics_kit` in `feeds/` (it stopped with `ModuleNotFoundError`).
- Guides: **`docs/WINDOWS_DEPLOYMENT_0.1.2.md`**, the numbered Windows walkthrough; versions in the guides are `<version>`.
**Part of Drishti i10a, the structure release (2026-12-11).** The extension API, Drishti AI, the platform engines and Rūpaka are products of their own, the server is carved into capability jars, and every Maven coordinate is `com.ash.drishtiplatform.<product>`. The versions that go together (the index repository's `COMPATIBILITY.md`, row `i10a`):

| Product | Version | Tag |
|---|---|---|
| Drishti (framework) | i10a | `v2.9.11.i_10a` |
| Drishti API | 0.9.0 | `v0.9.0` |
| Drishti AI | 0.9.0 | `v0.9.0` |
| Drishti Platform Engines | 0.2.0 | `v0.2.0` |
| Rachana | 1.7.0 | `v1.7.0` |
| Drishti Elements | 3.8.1 | `v3.8.1` |
| Drishti Lake | 0.9.5 | `v0.9.5` |
| Drishti Tools | 1.2.0 | `v1.2.0` |
| GenUI sample | 1.2.2 | `v1.2.2` |
| Drishti Rūpaka | 0.9.0 | `v0.9.0` |
| Drishti Banking | 1.1.0 | `v1.1.0` |
| Drishti Risk | 0.2.5 | `v0.2.5` |
| Drishti Genomics | 0.1.2 | `v0.1.2` |

Known items of i10a (all products): some Python tools tests that start a JVM are load-sensitive (they pass alone); the Rūpaka standalone host is not in i10a (Rūpaka 0.9.0 is the `rupaka` module);
twelve framework mechanisms are covered only through Banking's tests; the Analytics engine is off by default until measured; the cluster Net tests are parked for Drill B (the final i10).

Upgrade from 0.1.1: build the i10a framework first ([Deployment and QA guide](https://github.com/drishti-platform/drishti/blob/v2.9.11.i_10a/docs/DEPLOYMENT_AND_QA_GUIDE.md), section 4.1) and the platform engines 0.2.0 (`engine-genomics-workbench`), then `tools/app.py install` here ([README](README.md), [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md)); on Windows [docs/WINDOWS_DEPLOYMENT_0.1.2.md](docs/WINDOWS_DEPLOYMENT.md).

## 0.1.1 (for Drishti framework i9f, `v2.9.11.i_9f`)

- Rebuilt and pinned on framework `v2.9.11.i_9f` (0.1.0 was built on `v2.9.11.i_9e`); the module, the pom and the console library carry version 0.1.1.
- Docs: README and QA guide follow the application install (`tools/app.py install`, `--app genomics`) and list the install, start and tool-guard tests with the variables they need (`DRISHTI_ENGINES_BUILD`).
- Tests: the H2 panel-equivalence tests of the genomics packs (`H2SamplePanelEquivalenceTest`, `H2FixturePanelEquivalenceTest`) have their own home, `tests/it`: an
  in-process Spring test project on the framework's SDK repository (framework tier), with this application's own showcase lake (`GenomicsShowcaseLake`: `testdata/`
  through the framework's lake loader, into a folder of the test run). They no longer need a `genomics-showcase` lake in the framework.
- Guides: `docs/DEPLOYMENT_GUIDE.md`, `docs/QA_GUIDE.md`, `docs/IDE_GUIDE.md` (and PDFs); IDE launchers in `run-configs/` and `drishti-genomics.code-workspace`.

## 0.1.0 (for Drishti framework i9e, `v2.9.11.i_9e`)

- First release as its own repository. The genomics module (VCF reader; kinds variant, sample, gene, cohort), its three packs (genomics, genomics
  showcase, protein engineering), the cohort showcase, the protein workbench, the lake, ClinVar and Ensembl feed definitions, the genomicist's Home, the
  Research lens, the variant lollipop visual, Help and guides moved out of the Drishti framework, which is now domain-free.
- `distribution/drishti.genomics.yaml`: the application's distribution (brand, Research lens, Home roles).
- The module is built by `drishti-module-parent` against the framework's SDK; the engine `engine-genomics-workbench` is pinned here, not packed by the
  framework.
- The start test runs the framework install plus this module through the SDK harness (`tests/test_start.py`).
