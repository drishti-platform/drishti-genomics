<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Drishti Genomics in IntelliJ IDEA, PyCharm and VS Code

How to build, test and run Drishti Genomics from the three IDEs. It follows the platform's one launcher standard: launchers are named
`Genomics: <verb> [<what>]`, live as ordinary `*.run.xml` files in the visible folder **`run-configs/`** (no `.idea` is checked in) and use only
Java, Python and Maven (no `.exe`, no shell script). VS Code uses the visible workspace file **`drishti-genomics.code-workspace`** (no hidden `.vscode/`
folder), whose tasks and launch entries carry the same names. Installing the application: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md); the suites the
launchers run: [QA_GUIDE.md](QA_GUIDE.md).

## Contents

1. [What each IDE does](#1-what-each-ide-does)
2. [One-time setup](#2-one-time-setup)
3. [The launchers](#3-the-launchers)
4. [IntelliJ IDEA: the Java module](#4-intellij-idea-the-java-module)
5. [PyCharm: tests, tools, the loader](#5-pycharm-tests-tools-the-loader)
6. [Visual Studio Code](#6-visual-studio-code)
7. [A first hour](#7-a-first-hour)
8. [When something does not work](#8-when-something-does-not-work)

## 1. What each IDE does

| IDE | Open this folder | It shows | What it is for |
|---|---|---|---|
| IntelliJ IDEA (Community or Ultimate) | this repository (its `pom.xml`) | folder **PyCharm-genomics-build** (with the Python plugin) | the Java module: edit, build, run the module's tests |
| PyCharm | this repository | folders **PyCharm-genomics-build**, **PyCharm-genomics-test** and **PyCharm-genomics-run** | the Python tests, the sample generator, the loader, the framework's module verifier |
| VS Code | `drishti-genomics.code-workspace` | Terminal, Run Task and the Run and Debug list | all of it in one window |

Open each folder in **one** IDE at a time; two IDEs on one folder fight over their settings. Every launcher in `run-configs/` is a Python configuration that calls `tools/fw.py`; IntelliJ lists them under *Unknown*
unless it has the Python plugin: without it, run them in PyCharm or run the Maven command of section 3 in a terminal.

## 2. One-time setup

1. **A JDK 21** (Linux `/usr/lib/jvm/java-21-openjdk-amd64`, Windows `C:\jdk-21`, macOS `/Library/Java/JavaVirtualMachines/jdk-21.jdk/Contents/Home`) and
   **Maven 3.9+** (IntelliJ's bundled Maven is the same Maven).
2. **A framework install** with `lib/` and `sdk/` ([DEPLOYMENT_GUIDE.md section 2.1](DEPLOYMENT_GUIDE.md#21-the-framework-install)). Its folder is the
   environment variable **`DRISHTI_FRAMEWORK`**, and Maven's download folder is **`DRISHTI_LOCAL_MAVEN_REPO`** (a folder of your own, never Maven's default repository).
   Set both once for the IDE: in *Run, Edit Configurations, Edit configuration templates* (Python, Maven), or in the environment you start the IDE from.
   IntelliJ and PyCharm do not expand environment variables in a run configuration, so the JetBrains run configurations in `run-configs/` call
   `tools/fw.py`, which reads `DRISHTI_FRAMEWORK` (and `DRISHTI_LOCAL_MAVEN_REPO`) and runs the framework's `tools/drishti.py` or Maven; it stops with a
   clear message when `DRISHTI_FRAMEWORK` is unset. No machine path is written in them. The VS Code workspace reads the variables directly.
3. **Environment for the tests.** The launchers inherit the environment of the IDE, so start the IDE from a terminal that has the variables
   ([QA_GUIDE.md section 1](QA_GUIDE.md#1-before-you-start)):

   ```bash
   export DRISHTI_FRAMEWORK=<your framework install>     # Windows PowerShell: $env:DRISHTI_FRAMEWORK = "<your framework install>"
   export DRISHTI_HOME=$DRISHTI_FRAMEWORK                  # the start test and the SDK build read DRISHTI_HOME
   export DRISHTI_LOCAL_MAVEN_REPO=<a Maven download folder of your own>
   ```

   (or set them in *Run, Edit Configurations, Environment variables* of one launcher; never permanently on the machine).
4. **IntelliJ:** *File, Project Structure, Project, SDK* = the JDK 21; *Settings, Build Tools, Maven, Runner, JRE* = *Use Project JDK* (Maven in the IDE
   ignores your shell's `JAVA_HOME`).
5. **PyCharm:** when it offers *Create a new virtual environment*, press **Cancel**: Drishti never creates one. *Settings, Project, Python
   Interpreter, Add Interpreter, Existing*, and choose **the Python you already prepared** (3.11 or newer, with `pytest`; for the browser tests also
   `playwright`). Nothing is installed for you.
6. **VS Code:** File, Open Workspace from File, `drishti-genomics.code-workspace`; accept the recommended extensions (Extension Pack for Java, Python,
   Pylance, YAML). Set the JDK path in the workspace's `java.configuration.runtimes` to yours, select the interpreter (*Python: Select Interpreter*),
   and start VS Code from the terminal that has `DRISHTI_FRAMEWORK`.

No IDE file is generated for you: a `.idea` folder you make yourself stays out of git.

## 3. The launchers

The same thirteen actions exist in each IDE; each row names the IDE that carries it.

| Launcher | Does | IntelliJ | PyCharm | VS Code task |
|---|---|---|---|---|
| `Genomics: build module` | `mvn -s <home>/sdk/settings.xml -Ddrishti.home=<home> clean verify`: Java tests, the `.dmod`, conformance C1 to C18 (through `tools/fw.py mvn`) | yes | yes | yes |
| `Genomics: build module (skip tests)` | the same with `-DskipTests` | yes | yes | yes |
| `Genomics: check docs` | `tools/check_docs.py` | | yes | yes |
| `Genomics: test docs guards` | `pytest tools/test_docs_guards.py` | | yes | yes |
| `Genomics: test start` | `pytest tests/test_start.py` (needs `DRISHTI_HOME`, the built `.dmod`) | | yes | yes |
| `Genomics: test loaders and tables` | `pytest tests/loaders tests/tools` (needs `DRISHTI_FRAMEWORK`) | | yes | yes |
| `Genomics: test console` | `pytest tests/console` (`DRISHTI_FRAMEWORK`, the `.dmod`, Playwright) | | yes | yes |
| `Genomics: test SDK build (heavy)` | `pytest tools/test_sdk_builds_genomics.py`: one Maven build; one heavy job at a time | | yes | yes |
| `Genomics: make samples` | `tools/make_samples.py`: the synthetic files in `data/samples` | | yes | yes |
| `Genomics: load files (dry run)` | `tools/genomics_run.py --from-dir data/samples --dry-run`: reads and checks, writes nothing | | yes | yes |
| `Genomics: verify module (manifest)` | `drishti.py module verify --manifest-only .`: prints `manifest ok: genomics <version>` | | yes | yes |
| `Genomics: verify module (conformance)` | `drishti.py module verify --conformance <dmod> --project .` | | yes | yes |
| `Genomics: run module alone` | `drishti.py module run <dmod>`: the kernel and this module on a free port | | yes | yes |

The framework's own tools are `<home>/tools/drishti.py`, so the verifier is the framework's, never a copy. Each launcher file begins with a comment saying
what it does and when to use it.

## 4. IntelliJ IDEA: the Java module

1. **File, Open**, choose this repository's root `pom.xml`, **Open as Project**. Wait for the Maven import and the indexing; the module is `genomics`
   (`java/genomics`). The parent POM `drishti-module-parent` comes from the framework's SDK folder, so the import needs the settings file:
   **Settings, Build Tools, Maven, User settings file** = `<home>/sdk/settings.xml` (tick *Override*), and under **Maven, Runner, Properties** add
   `drishti.home` = `<home>`. (The two build launchers pass the same two things themselves; setting them in the IDE lets the import and the tool
   window resolve the parent too.)
2. In the run drop-down, folder **PyCharm-genomics-build**: press **Genomics: build module** (Shift+F10). **You should see** `BUILD SUCCESS` and
   `java/genomics/target/dmod/genomics-<version>.dmod`.
3. **Run one Java test:** open `GenomicsHomeTest`, `ShowcaseTest` or `GenomicsDataTest` (`java/genomics/src/test/java/org/helixlab/genomics/`), press the
   gutter's green arrow, **Run**; **Debug** stops at your breakpoints. The module code sees the kernel API only: a class from the kernel's internals is
   not on the classpath (conformance C1 would fail it anyway).
4. The module is **not** run from IntelliJ's compiled classes: the server loads the packed `.dmod` stamped for the exec jar. To see the module live,
   build, then run `Genomics: run module alone` in PyCharm or VS Code, or install it ([DEPLOYMENT_GUIDE.md section 4](DEPLOYMENT_GUIDE.md#4-install-it-into-the-framework)).

IntelliJ Community has no JavaScript support: the visual's script (`elements/`) opens as text; edit it in VS Code.

## 5. PyCharm: tests, tools, the loader

1. **File, Open**, this repository's root. Set the interpreter once (section 2, step 5). The launchers are in the folders **PyCharm-genomics-test**
   and **PyCharm-genomics-run**.
2. Run **Genomics: check docs** first: it needs nothing and prints nothing when the documents are right.
3. After a build, run **Genomics: verify module (manifest)** (prints `manifest ok: genomics <version>`), then **Genomics: test start**. A skipped test names
   the missing variable in the *Run* window: set it ([QA_GUIDE.md section 1](QA_GUIDE.md#1-before-you-start)) and run again.
4. **Debug** (Shift+F9) any launcher: the test and tool launchers are plain Python configurations, so breakpoints in `tools/` and `tests/` work. The
   tests that start a server or a browser run the framework's harness as a child process: break in the test, not in the child.
5. **Genomics: make samples** then **Genomics: load files (dry run)** is the loader's rehearsal. The real load is a command-line step on the install
   that serves the lake ([DEPLOYMENT_GUIDE.md section 7](DEPLOYMENT_GUIDE.md#7-load-your-data)), so a click cannot write a real lake by accident.

## 6. Visual Studio Code

1. Install the extensions the workspace recommends. Open `drishti-genomics.code-workspace` (File, Open Workspace from File).
2. **Terminal, Run Task** lists the thirteen `Genomics:` tasks; **Run and Debug** (Ctrl+Shift+D) lists the seven Python launch entries (tests, the
   documentation check, the sample generator, the loader dry run), which run under the debugger with breakpoints. The Java tests appear in the **Testing**
   view once the Java extension has imported `java/genomics/pom.xml` (it needs the settings file and `drishti.home` of section 4, step 1; run
   *Genomics: build module* first, which does not).
3. The tasks read `${env:DRISHTI_FRAMEWORK}` and `${env:DRISHTI_LOCAL_MAVEN_REPO}`, so start VS Code from a terminal where they are set. On Windows the same tasks run in PowerShell with `py -3.13`.
4. **Several products in one window:** *File, Add Folder to Workspace* for each checkout (the framework, Rachana, Elements, Lake), then *Save Workspace
   As* into a folder of your own; each product's own workspace file keeps its tasks.

## 7. A first hour

| Step | Where | You should see |
|---|---|---|
| Build the framework once | its checkout: `python3 tools/drishti.py build jar`, then `build sdk` | `lib/` and `sdk/` in the folder `DRISHTI_FRAMEWORK` names |
| `Genomics: check docs` | any IDE | no output |
| `Genomics: build module` | IntelliJ or the task | `BUILD SUCCESS`, the `.dmod` |
| `Genomics: verify module (conformance)` | PyCharm or the task | exit 0 |
| `Genomics: test start` | PyCharm or the task | `3 passed` |
| `Genomics: make samples`, `Genomics: load files (dry run)` | PyCharm or the task | the files listed, nothing written |
| Install and start ([DEPLOYMENT_GUIDE.md section 6](DEPLOYMENT_GUIDE.md#6-start-and-verify)) | a terminal | the Genomics Home in the console |

## 8. When something does not work

| What you see | Cause and fix |
|---|---|
| *module not specified* in IntelliJ | close it, delete the `.idea` folder you made, reopen the root `pom.xml` |
| Maven cannot find `drishti-module-parent` | the launcher's `-s` path is wrong (`DRISHTI_FRAMEWORK` does not name the install), `sdk/` was not built, or the version in `pom.xml` differs from the install's |
| a Python launcher says *No module named pytest* | the interpreter is not the one you prepared: *Settings, Project, Python Interpreter* |
| a test is *skipped* | it names the variable it needs: set `DRISHTI_HOME` or `DRISHTI_FRAMEWORK` in the environment you start the IDE from |
| the Java runtime is older than 21 | *Project Structure* (IntelliJ), `java.configuration.runtimes` (VS Code), `DRISHTI_JAVA_HOME` (the framework's tools) |
| a launcher is missing from the list | the folder is `run-configs/`; IntelliJ and PyCharm read it when the project opens: reopen the project |
