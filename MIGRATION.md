<!--
  Project Drishti · Any data. Any domain. One grammar.
  Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
-->

# Moved from the framework (i9e phase 1): what still needs re-pointing

Everything below was copied unchanged from the framework branch `i9e/phase0`; each needs its paths and imports re-pointed at this repository
(and at `DRISHTI_FRAMEWORK`, a framework checkout or install) and then one run.

- `tests/framework/*.java` (the in-process Spring tests: GenomicsDistributionServerTest, ExplainAboutTest, ExplainGlossaryTest, AskEndToEndTest,
  H2FixturePanelEquivalenceTest, H2SamplePanelEquivalenceTest): they need the framework's `drishti-testkit` and test classes; run them as an
  application test module against the framework's SDK repository, or replace them by process tests through `sdk_harness.py`.
- `tests/console/*.py`, `tests/framework/test_*.py`: console tests that read `modules/genomics/...` and `config/...` of the framework tree.
- `tests/loaders/`: loader tests and fixtures (`tools/loaders/common/tests`).
- `tests/tools/`: the table-catalogue tests.
- `tools/packgen/*`, `testdata/`, `examples/genomics-fixture/`, `docs-design/`: the generators, committed data, the retired fixture pack, design mock-ups.
  The generators write into the framework's `data/testdata` layout: point them at `testdata/` here.
- `lakes/demo-tables.yaml`: the demo-lake table entries removed from the framework's `config/lakes/demo.yaml`.
- `engine-genomics-workbench` (drishti-engines) is still packed by the framework's `packaging/dist/pom.xml`; it moves to this application's pins.
