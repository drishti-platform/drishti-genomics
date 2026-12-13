<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
# Drishti Genomics: Windows deployment walkthrough

One path, numbered, copy-pasteable PowerShell, from a built Drishti framework to Genomics running, loaded with the sample cohort and checked. **No `.exe` is placed on the machine**: Java (the Temurin ZIP), Python (`py`) and Maven (its ZIP, unpacked)
only; every command is `py -3.13 tools\app.py ...` or `py -3.13 tools\drishti.py ...`. The reference is the [deployment guide](DEPLOYMENT_GUIDE.md); the tests are in the [QA guide](QA_GUIDE.md). **Genomics and Banking never mix in one install**: use a framework folder of its own for each.

**It starts where the framework walkthrough ends.** Do the steps 1 to 8 of [WINDOWS_DEPLOYMENT.md](https://github.com/drishti-platform/drishti/blob/main/docs/WINDOWS_DEPLOYMENT.md) first (Java, Python, the release, the build, the libraries, `setup`) and its step 4a (the module SDK):
they are not repeated here. The framework build also built the platform engines, among them the one Genomics installs (`engine-genomics-workbench`). Genomics needs the framework release its row in the index repository's COMPATIBILITY.md names: the revision in this repository's `.mvn\maven.config` is the one the package is stamped for.
**From a release**: the application bundle `drishti-genomics-<version>-source.zip` of the index repository's release page holds the framework, this repository at its tag and checksums. **From unreleased source**, the same steps work on a branch of this repository.

Folders: the platform `C:\drishti-platform` (the framework `C:\drishti-platform\drishti`, the engines `C:\drishti-platform\drishti-platform-engines`), Genomics `C:\drishti-platform\drishti-genomics`, Genomics' own folder `C:\drishti-apps\genomics`, the settings folder `$env:USERPROFILE\drishti-envs-genomics`.
One PowerShell window.

## 1. The window

```powershell
$env:JAVA_HOME = "C:\jdk-21"
$env:DRISHTI_JAVA_HOME = "C:\jdk-21"
$env:Path = "$env:JAVA_HOME\bin;$env:Path"
$m = (Get-ChildItem "$env:USERPROFILE\.m2\wrapper\dists" -Recurse -Filter mvn.cmd | Select-Object -First 1).DirectoryName
$env:Path = "$m;$env:Path"
mvn -version
$env:DRISHTI_HOME = "C:\drishti-platform\drishti"
$env:DRISHTI_FRAMEWORK = "C:\drishti-platform\drishti"
$env:DRISHTI_APP_HOME = "C:\drishti-apps\genomics"
$env:DRISHTI_ENVS = "$env:USERPROFILE\drishti-envs-genomics"
```

*You should see* `Apache Maven 3.9…` on Java 21. (`$m` is the Maven the framework's build fetched through its wrapper; without it, unpack Maven's ZIP anywhere and put its `bin` on the path the same way.) `DRISHTI_HOME` is needed by the build's conformance step in **this window only**; never set it permanently.

## 2. The source

**From a release**: unpack `drishti-genomics-<version>-source.zip` and move its `drishti-genomics` folder next to `drishti`. **From unreleased source**: the zip of a branch of this repository (the repository page, *Code, Download ZIP*), its folder renamed `drishti-genomics`.

```powershell
Expand-Archive "$env:USERPROFILE\Downloads\drishti-genomics-<version>-source.zip" -DestinationPath C:\drishti-unpack-genomics
Move-Item C:\drishti-unpack-genomics\drishti-genomics C:\drishti-platform\drishti-genomics
dir C:\drishti-platform\drishti-genomics
```

*You should see* `java`, `module.yaml`, `distribution`, `tools`, `docs`, `pom.xml`.

## 3. Build and pack

```powershell
cd C:\drishti-platform\drishti-genomics
mvn -s "$env:DRISHTI_HOME\sdk\settings.xml" "-Ddrishti.home=$env:DRISHTI_HOME" -DskipTests clean verify
dir java\genomics\target\dmod
```

*You should see* `all 18 conformance checks passed`, `BUILD SUCCESS` and `java\genomics\target\dmod\genomics-<version>.dmod` with its `.sha256`. (Leave `-DskipTests` out to run the module's own Java tests too, a few minutes more.) `Non-resolvable import POM` or
`drishti-module-parent` not found means the SDK of step 4a of the framework walkthrough is missing.

## 4. The settings folder, then install

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\drishti-envs-genomics" | Out-Null
Copy-Item "$env:USERPROFILE\drishti-envs\dev.ini" "$env:USERPROFILE\drishti-envs-genomics\base.ini"
py -3.13 tools\app.py install --engines-build C:\drishti-platform\drishti-platform-engines\java\engine-genomics-workbench\target
dir C:\drishti-apps\genomics\modules, C:\drishti-apps\genomics\engines
```

*You should see* `1 package(s) in …\modules: genomics-<version>.dmod`, `engine-genomics-workbench-<version>.jar` in `engines`, `distribution` and `console-plugins\genomics` placed, and `settings written: …\genomics.ini`. The `dev.ini` that the framework's `setup` made is the `base.ini` (folders and Python of the install).
The framework folder, `base.ini` and `secrets.ini` are never written. Stop the framework first when it runs.

## 5. Start, and check

```powershell
cd C:\drishti-platform\drishti
$env:DRISHTI_CONSOLE__PLUGINS__DIRS = "C:\drishti-apps\genomics\console-plugins"
py -3.13 tools\drishti.py --app genomics start all --demo
py -3.13 tools\drishti.py --app genomics status
py -3.13 tools\drishti.py --app genomics doctor --acceptance
```

*You should see* `server: up on http://<host>:18480`, `console: up on http://<host>:17480`, both `running … UP`, and one `PASS  Drishti acceptance: about product Drishti Genomics …` line (the stock check; Genomics declares none of its own). The first start takes 1 to 3 minutes.

## 6. Load the sample cohort

The sample files are synthetic: no real person is in them. The loader writes the lake `genomicslake`; it needs `DRISHTI_FRAMEWORK` (set in step 1). Stop the framework while it loads, or tell the running server: `--server http://<host>:18480` with `--token-file`.

```powershell
cd C:\drishti-platform\drishti-genomics
py -3.13 tools\genomics_run.py --dry-run (Get-ChildItem data\samples).FullName
py -3.13 tools\genomics_run.py (Get-ChildItem data\samples).FullName
```

*You should see* `dry run …: 120 variant, 24 sample, 8 gene; 0 rejected`, then `loaded gene … 8 rows`, `loaded sample … 24 rows`, `loaded variant … 120 rows (java)` and a closing line with `exit=0`. Start the framework again (step 5) if you stopped it.

## 7. The QA list

Open `http://<host>:17480` (the machine's real address, `ipconfig`), sign in as `drishti-dev-admin` / `drishti-dev-admin123`.

| ☐ | Check | You should see |
|---|---|---|
| ☐ | **Admin → Modules** | `genomics` on beside the four stock modules |
| ☐ | the title and tagline of the page | Drishti Genomics; Help is titled *Drishti Genomics Help* |
| ☐ | the command bar: `GENE TP53` | the gene page with its variants and the lollipop |
| ☐ | the command bar: `VARIANT HX-A001`, and a cohort page (`COHORT`, then pick one) | the variant and cohort pages |
| ☐ | the menu **Genomics** | variants, genes, cohorts, the showcase |
| ☐ | no banking word (counterparty, book, desk) on any page | none |
| ☐ | module-off: `C:\drishti-platform\drishti\config\modules\genomics.yaml` with `enabled: false`, `stop all`, start again, open `/m/genomics/variants` | `404 DRS-1025` in words; set `enabled: true` and restart |

## 8. Stop, upgrade, remove

```powershell
py -3.13 tools\drishti.py --app genomics stop all
```

**Upgrade:** stop; back up `C:\drishti-platform\drishti\data\delta\genomicslake` if you changed it; replace the repository folder with the new release; steps 3 and 4 again (`install` rewrites `genomics.ini`; remove the old `genomics-<old>.dmod` from `C:\drishti-apps\genomics\modules` first when the version changed); start.
**Roll back:** stop; put the previous `C:\drishti-apps\genomics` back. **Remove:** stop; delete `C:\drishti-apps\genomics` and `$env:USERPROFILE\drishti-envs-genomics\genomics.ini`; start without `--app genomics`.

## 9. When something stops

| You see | Why, and the fix |
|---|---|
| `refused: drishti.home (DRISHTI_HOME) is not set` in the Maven build | step 1's `DRISHTI_HOME` line in this window |
| `drishti-module-parent` cannot be resolved | `build sdk --framework` was not run in the framework (its step 4a), or the revision differs |
| `install`: `… engine-genomics-workbench-….jar is not there` | the platform engines are not built (framework walkthrough, step 4), or `--engines-build` names another folder |
| the package is refused: stamped for another build | the framework was rebuilt: steps 3 and 4 again |
| `genomics_run.py` stops naming the framework | `DRISHTI_FRAMEWORK` (step 1) |
| the Home is empty | step 6 has not run |
| a banking word on a page | the framework folder holds Banking's modules: Genomics needs its own install |
