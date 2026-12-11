<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Changelog

## Unreleased


- **Version 0.1.2 (i10a)**, built on the i10a framework. The version is stated in `module.yaml` and the two poms (the package name follows it). `tools/genomics_run.py` finds `genomics_kit` in `feeds/` (it stopped with `ModuleNotFoundError`).
- Guides: **`docs/WINDOWS_DEPLOYMENT_0.1.2.md`**, the numbered Windows walkthrough; versions in the guides are `<version>`.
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
