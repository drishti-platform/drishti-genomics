<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Drishti Genomics 0.1.0: release notes

Drishti Genomics is a domain application for Drishti: variants, genes, samples and cohorts, the cohort showcase and the protein workbench, on the one
Drishti framework (one server, one console). It runs on Drishti framework i9e (`v2.9.11.i_9e`). Every sample and variant shipped is synthetic.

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
  The full list is in [MIGRATION.md](https://github.com/drishti-platform/drishti-genomics/blob/v0.1.0/MIGRATION.md).
- **`engine-genomics-workbench` is still packed by the framework** (`drishti-engines`); this repository pins it but does not build it yet.
- **Unsigned package:** the module's hash list is verified; signatures are checked from a later framework release.
- **Windows** was not run for this release.
