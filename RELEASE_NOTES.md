<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Drishti Genomics 0.2.2: release notes

Every sample and variant shipped is synthetic. The full list is in [CHANGELOG.md](CHANGELOG.md).

## What changes for users

- Every page, command and figure is unchanged. The module's eight Sutras declare language level 1.9, and the module declares Elements `>=5.0 <6`.

## What changes for operators

- Install the module with a framework that carries Elements 5 and the Rachana libraries at level 1.9. The loader is run as `tools/genomics_run.py` from this repository; see [docs/guide.md](docs/guide.md).
- Every data contract of the module is checked to be valid YAML before the server reads it.

# Drishti Genomics 0.1.4: release notes

Release date: 2026-12-15.

Drishti Genomics 0.1.4 runs on Drishti framework i11 (`v2.9.11.i_11`) with Drishti Platform Engines 0.4.0 (`engine-genomics-workbench`) and Elements 4.1.0. Every sample and variant shipped is synthetic.

## What changes for users

- The module's documents and manifest call it Drishti Genomics. Every page, command and figure is as in 0.1.3.

## What changes for operators

- The revision is `2.9.11.i11` and the engines pin follows the framework's (Platform Engines 0.4.0): a 0.1.3 package does not load on i11, rebuild and install it. Upgrade: [README.md](README.md), [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md).
- The module's manifest block `bi:` is retired; the design example names `rupaka:`.

## Known issues

- **Tests moved from the framework are not all run here yet** (the Java tests of `tests/framework/*.java` that are not `tests/it`; see the repository's MIGRATION file).
- **Unsigned package:** the module's hash list is verified; signatures are checked from a later framework release.

The versions that go together:

| Product | Version | Tag |
|---|---|---|
| Drishti (framework) | i11 | `v2.9.11.i_11` |
| Drishti API | 0.11.0 | `v0.11.0` |
| Drishti AI | 0.9.1 | `v0.9.1` |
| Drishti Platform Engines | 0.4.0 | `v0.4.0` |
| Drishti Math | 0.2.0 | `v0.2.0` |
| Rachana | 1.9.0 | `v1.9.0` |
| Drishti Elements | 4.1.0 | `v4.1.0` |
| Drishti Lake | 0.10.0 | `v0.10.0` |
| Drishti Tools | 1.2.0 | `v1.2.0` |
| GenUI sample | 1.4.0 | `v1.4.0` |
| Drishti Rūpaka | 0.11.0 | `v0.11.0` |
| Drishti Banking | 1.3.0 | `v1.3.0` |
| Drishti Risk | 0.3.0 | `v0.3.0` |
| Drishti Genomics | 0.1.4 | `v0.1.4` |

# Drishti Genomics 0.1.3: release notes

Release date: 2026-12-12.

Drishti Genomics 0.1.3 runs on Drishti framework i10b (`v2.9.11.i_10b`) with Drishti Platform Engines 0.3.0 (`engine-genomics-workbench`) and Elements 4.0.1 (`>=4.0 <5`). Every sample and variant shipped is synthetic.

## What changes for users

- The pages are drawn with the fine libraries of Elements 4.0.1; every page, command and figure is as in 0.1.2.
- The six Bring-your-data guides of the commandless `genomics` pack link their contract files, which are named `<kind>.contract.yaml` as the other packs' are.

## What changes for operators

- The revision is `2.9.11.i10b` (`.mvn/maven.config`; the module parent and the IT project follow): a 0.1.2 package does not load on i10b, rebuild and install it. Upgrade: [README.md](README.md), [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) and, on Windows, [docs/WINDOWS_DEPLOYMENT.md](docs/WINDOWS_DEPLOYMENT.md).

## Known issues

- **Tests moved from the framework are not all run here yet** (the Java tests of `tests/framework/*.java` that are not `tests/it`; see MIGRATION.md).
- **Unsigned package:** the module's hash list is verified; signatures are checked from a later framework release.

The versions that go together:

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

# Drishti Genomics 0.1.2: release notes

Release date: 2026-12-11.

Drishti Genomics 0.1.2 runs on Drishti framework i10a (`v2.9.11.i_10a`) with Drishti Platform Engines 0.2.0 (`engine-genomics-workbench`). Every sample and variant shipped is synthetic.

## What changes for users

- Nothing changes on screen. The Genomics Home, the Research lens, Help and guides are as in 0.1.1.

## What changes for operators

- The revision is `2.9.11.i10a` (`.mvn/maven.config`; the module parent and the IT project follow); `tools/genomics_run.py` finds `genomics_kit` in `feeds/` (it stopped with `ModuleNotFoundError`).
- Upgrade: [README.md](README.md), [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) and, on Windows, [docs/WINDOWS_DEPLOYMENT_0.1.2.md](docs/WINDOWS_DEPLOYMENT.md).

## Known issues

- **Tests moved from the framework are not all run here yet** (the Java tests of `tests/framework/*.java` that are not `tests/it`; see MIGRATION.md).
- **Unsigned package:** the module's hash list is verified; signatures are checked from a later framework release.

The versions that go together:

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

# Drishti Genomics 0.1.1: release notes

Drishti Genomics is a domain application for Drishti: variants, genes, samples and cohorts, the cohort showcase and the protein workbench, on the one
Drishti framework (one server, one console). It runs on Drishti framework i9f (`v2.9.11.i_9f`). Every sample and variant shipped is synthetic.

## What changes for users

- Genomics is a separate application. It carries its own Home for the genomicist, the Research lens, its Help and guides; the framework alone shows none
  of them, and carries no finance either way: a Genomics install has no counterparty, book or desk.

## What changes for operators

- Install the module and `engine-genomics-workbench` (pinned by this repository) into a framework folder; select `distribution/drishti.genomics.yaml`.
  See [README.md](README.md).
- Your own files load with `tools/loaders/genomics/genomics_run.py` (`--dry-run` first).
- Genomics and Banking are separate installs; one install runs one application.

## Known issues

- **Tests moved from the framework are not all run here yet.** The Java tests of `tests/framework/*.java` (the two H2 panel tests moved to `tests/it` and run) and the files under
  `tests/framework/cut-from-framework/` are kept as text and are not run by any suite; they need the framework's test kit or a rewrite as process tests.
  The full list is in [MIGRATION.md](https://github.com/drishti-platform/drishti-genomics/blob/v0.1.1/MIGRATION.md).
- **`engine-genomics-workbench` is still packed by the framework** (`drishti-engines`); this repository pins it but does not build it yet.
- **Unsigned package:** the module's hash list is verified; signatures are checked from a later framework release.
- **Windows** was not run for this release.
