"""What the vesicle, poisoned-mitochondrion, ATP-stage, objective and base-share plates show.

Drawn by ``otk.pictures.vesicle_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

VESICLES = ("phagocytosis", "pinocytosis", "receptor", "exocytosis")
#: Substance: oxygen used, proton gradient and ATP made, each in % of an untreated mitochondrion.
MITO_STATES = {"untreated": (100, 100, 100), "synthase_block": (20, 135, 5),
               "uncoupler": (170, 20, 8), "chain_block": (3, 12, 5)}
#: Stage: ATP made in it for one glucose (net; the last is the usual estimate).
ATP_STAGES = {"glycolysis": 2, "link": 0, "krebs": 2, "chain": 28}
#: Objective: (power, numerical aperture, working distance in mm, immersion oil).
OBJECTIVES = {"four": (4, 0.10, 18.0, False), "ten": (10, 0.25, 7.0, False),
              "forty": (40, 0.65, 0.6, False), "hundred": (100, 1.25, 0.15, True)}
#: Nucleic acid: % of A, G, C, and T or U.
BASES = {"single_dna": (27, 23, 27, 23), "single_rna": (31, 18, 24, 27),
         "double_dna": (29, 21, 21, 29), "double_rna": (22, 28, 28, 22)}

VESICLE_PANELS = balanced("vesicle_kinds", VESICLES)
MITO_PANELS = balanced("mito_poisons", tuple(MITO_STATES))
ATP_PLATES = balanced("atp_stages", tuple(ATP_STAGES))
OBJECTIVE_PANELS = balanced("objective_lenses", tuple(OBJECTIVES))
BASE_PANELS = balanced("base_shares", tuple(BASES))
