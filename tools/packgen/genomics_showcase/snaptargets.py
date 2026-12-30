# Project Drishti · Any data. Any domain. One grammar.
#
# Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>.
# All rights reserved.
#
# PROPRIETARY AND CONFIDENTIAL.
#
# This file is the confidential and proprietary property of Ashutosh Sinha.
# Unauthorised copying, use, modification, distribution or disclosure of this
# file, via any medium, is strictly prohibited except with the express prior
# written permission of the copyright holder.
#
# See the LICENSE file in the root of this repository for the full terms.

"""The framework's snapshot writer (tools/testdata/publicsnap.py) with this application's three packs registered in its table: the genomics
showcase, its protein-engineering pack and the module's own sample pack. The framework no longer lists them; they are this repository's.
Import this module instead of publicsnap."""
from __future__ import annotations

import sys
from pathlib import Path

import files  # noqa: F401  (puts the framework's tools folders on the path)
import publicsnap  # noqa: E402

for _name, _entry in {
    # the genomics module's showcase (docs/guide.md): synthetic, seeded, so the date is the generator's own
    "genomics-showcase": {"connector": "genomics-showcase-store", "lake": "genomics-showcase", "captured": "2026-11-16",
                          "source": "the seeded synthetic generator (python3 tools/packgen/genomics_showcase/make.py)",
                          "keys": {"study-gene": "GENE", "study-sample": "SAMPLE_ID", "study-variant": "VARIANT_ID",
                                   "variant-call": "CALL_ID", "association": "ASSOC_ID", "cnv-segment": "SEGMENT_ID",
                                   "pathway-gene": "PATHWAY_GENE_ID"}},
    # the genomics module's own tables (variant, sample, gene) from its synthetic sample files, in the genomics lake the genomics loader fills
    "genomics": {"connector": "genomics-store", "lake": "genomicslake", "dates": "last", "captured": "2026-11-16",
                 "source": "the module's synthetic samples read by the genomics loader's readers (python3 tools/packgen/genomics_module/make.py)",
                 "keys": {"variant": "VARIANT_ID", "sample": "SAMPLE_ID", "gene": "GENE"}},
    "protein-engineering": {"connector": "protein-engineering-store", "lake": "genomics-showcase", "captured": "2026-11-16",
                            "source": "the seeded synthetic generator (python3 tools/packgen/genomics_showcase/make.py)",
                            "keys": {"protein": "PROTEIN", "residue": "RESIDUE_ID", "residue-contact": "CONTACT_ID",
                                     "dms-score": "SCORE_ID", "design": "DESIGN_ID", "design-mutation": "DESIGN_MUTATION_ID",
                                     "design-round": "ROUND_ID"}},
}.items():
    publicsnap.PACKS.setdefault(_name, _entry)
publicsnap.REFRESH.setdefault("genomics-showcase", "python3 tools/packgen/genomics_showcase/make.py")
publicsnap.REFRESH.setdefault("genomics", "python3 tools/packgen/genomics_module/make.py")
publicsnap.REFRESH.setdefault("protein-engineering", "python3 tools/packgen/genomics_showcase/make.py")

sys.modules[__name__] = publicsnap      # `import snaptargets as SNAP` is publicsnap itself, with the packs above in its table
