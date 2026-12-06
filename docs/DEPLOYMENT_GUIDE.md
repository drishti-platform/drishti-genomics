<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Drishti Genomics: deployment guide

How to install Drishti Genomics 0.1.0 into a Drishti framework install, verify it, upgrade it and roll it back, on Linux, Windows and macOS. For
the checks after an install, [QA_GUIDE.md](QA_GUIDE.md); for building it from an IDE, [IDE_GUIDE.md](IDE_GUIDE.md).

Drishti Genomics is **an application, not a second server**: a module package (`genomics-0.1.0.dmod`), one engine jar, and a distribution file
that the framework's one server and console load. The framework guide (the framework release's `DEPLOYMENT_AND_QA_GUIDE.md`) owns everything about the framework itself (settings file, secrets, security, services, clusters); this guide covers only
what the application adds. **Genomics and Banking never mix in one install.**

## Contents

1. [What you deploy](#1-what-you-deploy)
2. [Prepare your environment](#2-prepare-your-environment)
3. [Build the module](#3-build-the-module)
4. [Install it into the framework](#4-install-it-into-the-framework)
5. [Configure](#5-configure)
6. [Start, and verify](#6-start-and-verify)
7. [Load your data](#7-load-your-data)
8. [Run as a service](#8-run-as-a-service)
9. [Upgrade](#9-upgrade)
10. [Roll back](#10-roll-back)
11. [When something stops](#11-when-something-stops)

## 1. What you deploy

| Part | Where it comes from | Where it goes |
|---|---|---|
| The module package `genomics-0.1.0.dmod` (and its `.sha256`) | built here: `java/genomics/target/dmod/` | `<home>/modules/` |
| The engine `engine-genomics-workbench-<version>.jar` | the version `drishti.engines.version` of `pom.xml` names (0.1.0), built by the Drishti Engines repository | `<home>/lib/engines/` |
| The distribution file `drishti.genomics.yaml` | `distribution/` of this repository | stays where it is: you name its path when you start |
| Your data: VCF files and gene, sample and cohort tables | you | the lake `genomicslake`, through the loader ([7](#7-load-your-data)) |

`<home>` is the framework install folder: the folder with `lib/`, `modules/`, `tools/drishti.py` and (for building) `sdk/`. The module needs the
framework revision `.mvn/maven.config` names (`-Drevision=2.9.11.i9e`, release `v2.9.11.i_9e`); a package stamped for another server jar is refused at
start, by name.

## 2. Prepare your environment

| Need | Linux (Ubuntu 22.04+, RHEL 9+) | Windows 10/11, Server 2019+ | macOS 13+ |
|---|---|---|---|
| **Java 21** (a JDK) | `sudo apt install openjdk-21-jdk` | Temurin 21 ZIP unpacked to `C:\jdk-21` | `brew install openjdk@21` |
| **Maven 3.9+** (only to build the module) | `sudo apt install maven` | the Maven ZIP unpacked, its `bin` on the `PATH` | `brew install maven` |
| **Python 3.11+** (the release is tested on 3.13) | `python3` | `py -3.13` | `python3` (`brew install python@3.13`) |
| The framework install | [2.1](#21-the-framework-install) | the same | the same |

Windows needs nothing beyond Java, Maven and Python: no `.exe` is copied anywhere. Drishti never creates a virtual environment and never
installs a library for you: `drishti.py setup` of the framework checks the machine and prints the command you run yourself.

```bash
java -version          # openjdk version "21.…"
mvn -version           # Apache Maven 3.9 …, running on Java 21
python3 --version      # 3.11 or newer   (Windows: py -3.13 --version)
```

### 2.1 The framework install

You need a framework folder at the revision named above, built once with its own tools (the framework's guide shows every step):

```bash
cd <framework checkout>
python3 tools/drishti.py build jar        # lib/drishti-server-2.9.11.i9e-exec.jar
python3 tools/drishti.py build sdk        # sdk/: the Module SDK (settings.xml, repo/, harness/) a module builds against
```

On Windows `py -3.13 tools\drishti.py build jar`, then `build sdk`. A release bundle of the framework already holds both. Call the folder `DRISHTI_HOME`
below; the commands that need it name it, nothing sets it for you permanently (a variable that outlives its folder is the commonest cause of a
wrong-install error):

| | Linux and macOS | Windows PowerShell |
|---|---|---|
| This terminal only | `export DRISHTI_HOME=<framework install>` | `$env:DRISHTI_HOME = "<framework install>"` |

Check it: `python3 "$DRISHTI_HOME/tools/drishti.py" doctor` (Windows: `py -3.13 "$env:DRISHTI_HOME\tools\drishti.py" doctor`) prints green lines and
exits 0, or says what to fix.

## 3. Build the module

From the root of this repository. The module's tests run in this build, and the framework's packer and verifier then pack the `.dmod` and run the
fourteen conformance checks (C1 to C14) on it; a failed check fails the build.

```bash
# Linux and macOS
mvn -s "$DRISHTI_HOME/sdk/settings.xml" -Ddrishti.home="$DRISHTI_HOME" clean verify
```

```powershell
# Windows PowerShell
mvn -s "$env:DRISHTI_HOME\sdk\settings.xml" "-Ddrishti.home=$env:DRISHTI_HOME" clean verify
```

Add `-DskipTests` to pack without running the module's tests. Add `-Dmaven.repo.local=<a folder>` to keep the build's downloads out of Maven's default repository (`DRISHTI_LOCAL_MAVEN_REPO` names it).
**You should see:** `BUILD SUCCESS` and `java/genomics/target/dmod/genomics-0.1.0.dmod` with `genomics-0.1.0.dmod.sha256` beside it.

Check the package once more, by the framework's own verifier (exit 0 when every rule holds):

```bash
python3 "$DRISHTI_HOME/tools/drishti.py" module verify --conformance java/genomics/target/dmod/genomics-0.1.0.dmod --project .
python3 "$DRISHTI_HOME/tools/drishti.py" module inspect java/genomics/target/dmod/genomics-0.1.0.dmod
```

Windows: `py -3.13 "$env:DRISHTI_HOME\tools\drishti.py" module verify --conformance java\genomics\target\dmod\genomics-0.1.0.dmod --project .`
Without a build, the manifest alone: `drishti.py module verify --manifest-only .` prints `manifest ok: genomics 0.1.0`.

Try the module alone before you install it, on a free port and a temporary data folder (never the framework's own ports):
`python3 "$DRISHTI_HOME/tools/drishti.py" module run java/genomics/target/dmod/genomics-0.1.0.dmod`.

## 4. Install it into the framework

Stop the framework first if it runs (`python3 tools/drishti.py stop all` in `<home>`). Then place the two files; nothing else of the framework changes.

> **What the install touches.** It places **only packaged artefacts** into the framework install's plug-in slots: the `.dmod` into `modules/` and the
> engine jar into `lib/engines/`. Nothing else of the framework install is changed (`drishti.py module install` also writes `modules/first-party.yaml`;
> a plain copy leaves it). The console part is read from the application's own folder: name it in the console's `plugins.dirs` (a list),
> `--console-plugins <app folder>`. In i9f the application gets its own folders and never touches the framework install.

```bash
# Linux and macOS
cp java/genomics/target/dmod/genomics-0.1.0.dmod       "$DRISHTI_HOME/modules/"
cp <engines build>/engine-genomics-workbench-0.1.0.jar "$DRISHTI_HOME/lib/engines/"
python3 "$DRISHTI_HOME/tools/drishti.py" module list           # genomics-0.1.0.dmod is listed
```

```powershell
# Windows PowerShell
Copy-Item java\genomics\target\dmod\genomics-0.1.0.dmod "$env:DRISHTI_HOME\modules\"
Copy-Item <engines build>\engine-genomics-workbench-0.1.0.jar "$env:DRISHTI_HOME\lib\engines\"
py -3.13 "$env:DRISHTI_HOME\tools\drishti.py" module list
```

An install that already runs Banking keeps its own modules and distribution; install Genomics into **its own** framework folder.

## 5. Configure

- **The application.** Start the framework with this distribution file ([6](#6-start-and-verify)); it names the brand, the Research lens, the
  Genomics Home and the roles that open it (`genomicist`, `geneticist`, `genomics-reader`). Copy the file and edit the copy to rebrand; the product
  name, owner and copyright come from it only.
- **The module's own settings** (each setting, its default, its environment variable) are in [SETTINGS.md](SETTINGS.md), generated from the code.
- **Framework settings and secrets** (token secret, session secret, security on, the data folder, ports): the framework guide, sections 1.5, 1.6 and 5.
  Secrets go in an env-file the service account alone can read, never in a settings file or a profile.
- **The lake** is `genomicslake` (`lakes/genomicslake.yaml`): a Delta lake under `<data>/delta/genomicslake`. The data folder is the framework's
  `drishti.data.dir`; put it on a disk with room for your cohorts.
- **The feeds** (ClinVar, Ensembl) are definitions in `feeds/`; they run only when you run them ([7](#7-load-your-data)). Nothing needs a network
  at start.

## 6. Start, and verify

```bash
# Linux and macOS (in the framework folder)
cd "$DRISHTI_HOME"
python3 tools/drishti.py start server --background --distribution <this repository>/distribution/drishti.genomics.yaml
python3 tools/drishti.py start console --background --distribution <this repository>/distribution/drishti.genomics.yaml
python3 tools/drishti.py status
```

```powershell
# Windows PowerShell
cd $env:DRISHTI_HOME
py -3.13 tools\drishti.py start server --background --distribution <this repository>\distribution\drishti.genomics.yaml
py -3.13 tools\drishti.py start console --background --distribution <this repository>\distribution\drishti.genomics.yaml
py -3.13 tools\drishti.py status
```

Add `--home <folder>` if the tools you run are not the install's own, and `--env-file <file>` for the secrets. Verify, step by step:

| # | Check | You should see |
|---|---|---|
| 1 | `drishti.py module list` | `genomics-0.1.0.dmod` |
| 2 | `drishti.py status` | the server and the console running |
| 3 | `drishti.py doctor --server http://<host>:<server port>` (add `--token-file <file>` once security is on) | green lines, exit 0 |
| 4 | `drishti.py module list --loaded --server http://<host>:<server port> --token-file <file>` (an administrator's token) | `genomics` loaded and on |
| 5 | `GET /api/v1/modules` with the token | `genomics` among the modules, `off` empty, the `research` lens |
| 6 | the console, signed in | the title and tagline of your distribution; a genomicist's **Home**; the menu **Genomics**; Help titled *Drishti Genomics Help* |
| 7 | the command line: `GENE TP53`, `COHORT COH-A`, `VARIANT HX-A001` (after the sample data is loaded, [7](#7-load-your-data)) | the gene, cohort and variant pages |
| 8 | the page text of the whole console | no counterparty, book, desk or other banking word |

The server and console ports are the framework's (`--port`, settings file); give people the machine's real address, not `localhost`.

## 7. Load your data

Every file goes through the genomics loader, which writes the lake `genomicslake`; the module opens no file itself. The loader needs the framework's
loader kit: `DRISHTI_HOME` (or `DRISHTI_FRAMEWORK`) names the folder that has `tools/loaders/common`.

```bash
python3 tools/genomics_run.py --help                       # every option
python3 tools/genomics_run.py --dry-run data/samples/*      # read and check; writes and moves nothing
python3 tools/genomics_run.py data/samples/*               # load: VCF (.vcf, .vcf.gz), gene, sample, cohort tables
python3 "$DRISHTI_HOME/tools/drishti.py" lake status --lake genomicslake
```

`--server http://<host>:<port> --token-file <file>` tells a running server the data landed; `--lake-root <folder> --out <folder>` writes a scratch copy
and touches nothing real. The sample files (`data/samples/`, from `python3 tools/make_samples.py`) are synthetic: no real person is in them. The
loader's pages: [load-genomics-files](guides/loads/load-genomics-files.md), [ClinVar](guides/loads/load-clinvar.md),
[Ensembl genes](guides/loads/load-ensembl-genes.md).

## 8. Run as a service

The framework's services run the application unchanged: the unit, task or agent is the framework's (section 8 of the framework release's `DEPLOYMENT_AND_QA_GUIDE.md`) with **one addition: the distribution file** on the start line.

- **Linux (systemd).** Run the framework's `drishti-server.service` and `drishti-console.service` through the command that takes the distribution: in each
  unit's `ExecStart`, `tools/drishti.py start server --distribution <path to drishti.genomics.yaml>` (and `start console --distribution <path>`), with the
  secrets in `EnvironmentFile=`. Then `systemctl daemon-reload` and `systemctl restart drishti-server drishti-console`.
- **Windows (a scheduled task, no service wrapper).** The task's argument is
  `C:\drishti\tools\drishti.py start server --heap 4g --distribution C:\drishti-apps\genomics\distribution\drishti.genomics.yaml --env-file C:\drishti-secrets\drishti.env`,
  run with `py -3.13` or the all-users Python; the console's task is the same with `start console`.
- **macOS (launchd).** The framework's plist runs the jar; make the plist's `ProgramArguments` run `tools/drishti.py start server --distribution <path>` (the console's the same with `start console`) under the
  Python of the install, then `launchctl unload` and `launchctl load` the plist.

## 9. Upgrade

A new Genomics release names the framework revision it needs (`CHANGELOG.md`, `.mvn/maven.config`). **Upgrade the framework first when the revision
changed** (its own upgrade steps), then the application. Your data is never migrated: the lake keeps its tables, and a release that changes a
contract says so in `RELEASE_NOTES.md`.

1. Back up the lake: stop the framework, copy `<data>/delta/genomicslake` (and the data folder's `identity/` if security is on).
2. Keep the old package: `mkdir <home>/modules.previous` **outside `modules/`**, and move `genomics-<old>.dmod` and its `.sha256` there (a second
   `.dmod` left in `modules/` would be loaded too). Do the same for the old engine jar from `lib/engines/` into `lib/engines.previous/`.
3. Build the new release ([3](#3-build-the-module)) at its tag, verify it, copy the new `.dmod` and engine jar in ([4](#4-install-it-into-the-framework)).
4. Start ([6](#6-start-and-verify)) and run the checks of that section.

On a cluster, upgrade node by node as the framework's rolling upgrade says; every node needs the same `.dmod` and engine jar.

## 10. Roll back

Stop the framework, move the new `genomics-<new>.dmod` and engine jar out of `modules/` and `lib/engines/`, move the old ones back from
`modules.previous` and `lib/engines.previous`, and start ([6](#6-start-and-verify)). If the upgrade changed the lake, put the backup copy of
`genomicslake` back first. Nothing else needs undoing: the application keeps no state outside the lake and the framework's data folder.

To remove Genomics altogether: stop, take the `.dmod` and the engine jar out, start the framework without this distribution file.

## 11. When something stops

| What you see | Why, and the fix |
|---|---|
| the start stops and names module `genomics` | the distribution requires it and no `.dmod` is in `modules/`: install it ([4](#4-install-it-into-the-framework)) |
| the package is refused: *stamped for another build* | it was packed against another server jar: build again with `-Ddrishti.home` of **this** install |
| `module verify --conformance` fails a check | the output names the check (C1 to C14) and the file; fix it, build again |
| Maven cannot resolve `drishti-module-parent` | the `-s <home>/sdk/settings.xml` is missing, or `sdk/` was not built (`drishti.py build sdk`), or the version in `pom.xml` differs from the install's |
| Java older than 21 | every Drishti tool refuses it by name: set `DRISHTI_JAVA_HOME` or `JAVA_HOME` to a JDK 21 |
| the Home is empty | the lake has no tables yet: load the sample files ([7](#7-load-your-data)) |
| a banking word on a page | the install has Banking modules in `modules/`: Genomics needs its own install |
