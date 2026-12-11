<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Drishti Genomics: QA guide

The test suites of this repository, how to run each, what green looks like, and the manual checks to tick on each operating system. Installing the
application: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md). The IDE launchers that run these suites: [IDE_GUIDE.md](IDE_GUIDE.md).

## Contents

1. [Before you start](#1-before-you-start)
2. [The suites](#2-the-suites)
3. [Run them](#3-run-them)
4. [What green looks like](#4-what-green-looks-like)
5. [The manual checks](#5-the-manual-checks)

## 1. Before you start

Tests never create a virtual environment and never install a library: the Python you run them with already has `pytest` (and, for the browser tests,
`playwright` with a Chromium you installed yourself: `python3 -m playwright install chromium`, into your own profile). Windows: `py -3.13` for `python3`.

Two variables tell the tests where the framework is. Set them in the terminal (or in the IDE launcher, [IDE_GUIDE.md](IDE_GUIDE.md)) and never
permanently:

| Variable | Names | Needed by |
|---|---|---|
| `DRISHTI_HOME` | a framework **install** with `lib/` (the exec jar) and `sdk/` (`drishti.py build jar`, `build sdk`) | the start test, the SDK build test, the loader |
| `DRISHTI_FRAMEWORK` | a framework **checkout or install** that has `drishti-console/` (the console's test harness) | `tests/console`, `tests/framework`, the loader tests. `DRISHTI_HOME` serves when `DRISHTI_FRAMEWORK` is not set |
| `DRISHTI_LOCAL_MAVEN_REPO` | a folder for Maven's downloads (never Maven's default repository) | the SDK build test |
| `DRISHTI_ENGINES_BUILD` | the folder `drishti-platform-engines` built `engine-genomics-workbench-<version>.jar` in | `tests/tools/test_app_start.py` (the install-and-start test) |

A test whose variable is missing is **skipped with its reason**, never failed: the skip line tells you which variable to set.

Run **one heavy job at a time**: the SDK build test, the browser tests and a framework build each start a Maven or a server process.

## 2. The suites

| Suite | Where | What it proves | Needs |
|---|---|---|---|
| Module unit tests | `java/genomics/src/test` (`GenomicsHomeTest`, `ShowcaseTest`, `GenomicsDataTest`) | the Home, the showcase and the data readers | JDK 21, Maven, `DRISHTI_HOME` |
| Conformance C1 to C14 | run by the build, or `drishti.py module verify --conformance` | the package rules, the API ranges, licence headers, only the kernel API used | the framework's exec jar |
| Documentation guards | `tools/check_docs.py`, `tools/test_docs_guards.py` | every relative link and `#anchor` resolves; every file has the copyright header; no unfinished marker, no path into a framework checkout, no orphan document | Python only |
| Start tests | `tests/test_start.py` | the kernel plus this module, and nothing else, starts on a free port; without the module the distribution is refused by name (exit 2); the catalogue, Homes, commands, lake tables and GenUI fragments name no banking word | `DRISHTI_HOME`, the built `.dmod` |
| SDK build test | `tools/test_sdk_builds_genomics.py` | the repository builds against the SDK folder alone (no kernel source): tests run, the `.dmod` is packed, the conformance checks pass. **Heavy: one Maven build** | `DRISHTI_HOME`, `mvn`, `DRISHTI_LOCAL_MAVEN_REPO` |
| Loader tests | `tests/loaders` | VCF, gene, sample and cohort tables become the contract's rows; ClinVar and Ensembl feeds | `DRISHTI_FRAMEWORK` |
| H2 panel tests | `tests/it` (`H2SamplePanelEquivalenceTest`, `H2FixturePanelEquivalenceTest`) | the converted screens of the genomics packs draw what their inline panels drew, over this application's own showcase lake built from `testdata/` | `DRISHTI_FRAMEWORK` (built with `build jar` and `build sdk --framework`), `DRISHTI_PYTHON`, `DRISHTI_LOCAL_MAVEN_REPO` |
| Table tests | `tests/tools/test_genomics_tables.py` | the table catalogue of the lake | none |
| Application install tests | `tests/tools/test_app_install.py`, `tests/tools/test_app_start.py` | `tools/app.py install` writes only the application's own folder and `genomics.ini` (never the framework install, `base.ini` or `secrets.ini`); an installed application starts with `--app genomics` | `DRISHTI_FRAMEWORK`; the start test also the built `.dmod` and `DRISHTI_ENGINES_BUILD` |
| Tool guards | `tools/test_fw.py`, `tools/test_no_machine_paths.py` | the framework locator finds the install only through its variable; no launcher, script, default or document names a machine folder | Python only |
| Console tests | `tests/console` (`test_genomics_lake.py`, `test_genomics_module.py`) | the lake builds from `testdata/`; the module's pages and API answer | `DRISHTI_FRAMEWORK` |
| Browser tests | `tests/console/test_genomics_walk_browser.py`, `tests/framework/test_*_browser.py` | a browser walks the pages with no finance anywhere, the samples admin page, the modules beside the jar | `DRISHTI_FRAMEWORK`, the built `.dmod`, Playwright with Chromium |

The other Java tests of `tests/framework/*.java` and the files under `tests/framework/cut-from-framework/` are kept as text for the work listed in
[MIGRATION.md](https://github.com/drishti-platform/drishti-genomics/blob/v0.1.0/MIGRATION.md); they are not run by any suite above.

## 3. Run them

From the root of this repository.

```bash
# the documentation guards (no framework needed)
python3 tools/check_docs.py                         # prints the problems; exit 1 when there are any
python3 -m pytest -q tools/test_docs_guards.py tools/test_fw.py tools/test_no_machine_paths.py

# build the module and run its Java tests, pack the .dmod, run C1-C14 (Linux and macOS)
mvn -s "$DRISHTI_HOME/sdk/settings.xml" -Ddrishti.home="$DRISHTI_HOME" clean verify

# the start tests (need the .dmod from the build)
DRISHTI_HOME=<framework install> python3 -m pytest -q tests/test_start.py

# the H2 panel tests (heavy: a Maven build and a server; the framework built with `build jar` and `build sdk --framework`)
# after the module build above (the tests run on its .dmod); -Ddrishti.python: an interpreter with the drishti_lake wheel and deltalake
mvn -f tests/it/pom.xml -s "$DRISHTI_FRAMEWORK/sdk/settings.xml" -Drevision=<revision> -Ddrishti.framework="$DRISHTI_FRAMEWORK" -Ddrishti.python=<python> clean verify

# the loaders and the table catalogue
DRISHTI_FRAMEWORK=<framework> python3 -m pytest -q tests/loaders tests/tools

# the console and browser tests
DRISHTI_FRAMEWORK=<framework> python3 -m pytest -q tests/console tests/framework

# the module's lane alone, by mark (static, kernel, module, module_genomics are registered in pytest.ini)
python3 -m pytest -q -m module_genomics

# the heavy one, on its own
DRISHTI_HOME=<framework install> DRISHTI_LOCAL_MAVEN_REPO=<folder> python3 -m pytest -q tools/test_sdk_builds_genomics.py
```

```powershell
# Windows PowerShell: the same, with `py -3.13 -m pytest` and the variables set for the terminal
$env:DRISHTI_HOME = "C:\drishti"; $env:DRISHTI_FRAMEWORK = "C:\drishti"
py -3.13 tools\check_docs.py
mvn -s "$env:DRISHTI_HOME\sdk\settings.xml" "-Ddrishti.home=$env:DRISHTI_HOME" clean verify
py -3.13 -m pytest -q tests\test_start.py tests\loaders tests\tools tests\console
```

Verify the packaged module by hand, with the framework's tool (exit 0 when every check holds):

```bash
export DRISHTI_HOME=<the framework install>
python3 "$DRISHTI_HOME/tools/drishti.py" module verify --conformance java/genomics/target/dmod/genomics-<version>.dmod --project .
```

## 4. What green looks like

- **Maven:** `Tests run: …, Failures: 0, Errors: 0` for the three test classes, then `BUILD SUCCESS`, and the `.dmod` with its `.sha256`.
- **Conformance:** every check C1 to C14 passes; the command exits 0.
- **pytest:** a last line of the form `N passed, M skipped`, **no `failed`, no `error`**. Read the skips: each prints its reason (`needs DRISHTI_HOME`,
  `needs the built module`, `not collected without a framework checkout`). A skip because you did not set a variable is fine to leave while you work
  on another suite; for a release **every suite runs with its variables set and none is skipped**.
- **`tools/check_docs.py`:** prints nothing and exits 0.
- **Start tests:** `genomics` in the output; the leak probe prints `probed`; the module-less start exits 2 naming `genomics`.
- Nothing is left behind: tests write into temporary folders and stop the processes they start by their exact process id; `git status` is clean after a run.

## 5. The manual checks

Install ([DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md), sections 3 to 7), then tick one column per operating system tested.

| # | Check | Expected | Windows | Linux | macOS |
|---|---|---|---|---|---|
| 1 | `java -version`; `mvn -version`; Python 3.11+; `drishti.py doctor` | Java 21; `doctor` exits 0 | ☐ | ☐ | ☐ |
| 2 | Windows only: nothing installed but Java, Maven and Python | no `.exe` copied; every command is `py -3.13 …` | ☐ | — | — |
| 3 | build the module | `BUILD SUCCESS`, the `.dmod` and its `.sha256` | ☐ | ☐ | ☐ |
| 4 | `module verify --conformance` | exit 0 | ☐ | ☐ | ☐ |
| 5 | `module run <dmod>` | a server on a free port with this module only; stop it | ☐ | ☐ | ☐ |
| 6 | `python3 tools/app.py install --app-home <app-home> --engines-build <folder>`; `drishti.py --app genomics module list` | `genomics-<version>.dmod`; only `<app-home>` and `genomics.ini` were written | ☐ | ☐ | ☐ |
| 7 | `drishti.py --app genomics start server` and `start console` | no `ERROR` in the logs; `status` shows both | ☐ | ☐ | ☐ |
| 8 | `module list --loaded` (administrator token) | `genomics` loaded and on | ☐ | ☐ | ☐ |
| 9 | the console: title, tagline, theme from the distribution | *Drishti Genomics*, its tagline | ☐ | ☐ | ☐ |
| 10 | sign in as a user with the role `genomicist` | the genomicist's Home with its cards | ☐ | ☐ | ☐ |
| 11 | lens menu | only **Research** | ☐ | ☐ | ☐ |
| 12 | `genomics_run.py --dry-run data/samples/*`, then load | `loaded variant … rows into lake genomicslake` lines; the dry run wrote nothing | ☐ | ☐ | ☐ |
| 13 | `drishti.py lake status --lake genomicslake` | the four tables with rows and a date | ☐ | ☐ | ☐ |
| 14 | command line: `GENE TP53`, `COHORT COH-A`, `VARIANT HX-A001` | each page opens with its data | ☐ | ☐ | ☐ |
| 15 | Genomics menu: variants, genes (with the lollipop), cohorts | tables and the lollipop visual draw; sort and filter work | ☐ | ☐ | ☐ |
| 16 | the cohort showcase and the protein workbench | the linked board; Manhattan plot, oncoprint, protein views draw; the guided mode steps through | ☐ | ☐ | ☐ |
| 17 | Help | *Drishti Genomics Help*; the guide and the three load pages open | ☐ | ☐ | ☐ |
| 18 | a search of every page text for `counterparty`, `book`, `desk` | none | ☐ | ☐ | ☐ |
| 19 | phone width (390 px) | one column, no sideways scroll | ☐ | ☐ | ☐ |
| 20 | stop, move the `.dmod` out, start | the start stops naming `genomics`; put it back and start again | ☐ | ☐ | ☐ |
| 21 | upgrade then roll back ([DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md), 9 and 10) | the old release runs again over the same lake | ☐ | ☐ | ☐ |
| 22 | service start at boot, stop | the process returns after a reboot | ☐ | ☐ | ☐ |
