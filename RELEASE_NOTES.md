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

- [Tests moved from the framework that are still being re-pointed at this repository: see MIGRATION.md; list the parked rows at the freeze.]
