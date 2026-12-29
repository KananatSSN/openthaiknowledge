"""What the receptor, calcium, egg-cell-line, monthly-cycle and testis plates show.

Drawn by ``otk.pictures.endocrine_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

RECEPTORS = ("g_protein", "kinase", "intracellular", "channel")
CALCIUM_PARTS = ("parathyroid", "osteoclast", "tubule", "intestine")
#: Cell: (chromosomes, chromatids in each); an animal with 2n = 6.
EGG_LINE = {"oogonium": (6, 1), "primary": (6, 2), "secondary": (3, 2), "ovum": (3, 1)}
CYCLE_HORMONES = ("fsh", "lh", "estrogen", "progesterone")
#: Man: (FSH, LH, testosterone, inhibin), healthy = 100.
TESTIS_CASES = {"healthy": (100, 100, 100, 100), "sertoli_damage": (220, 105, 100, 15), "leydig_damage": (125, 225, 15, 90), "pituitary_damage": (12, 10, 14, 25)}

RECEPTOR_PANELS = balanced("receptor_kinds", RECEPTORS)
CALCIUM_PLATES = balanced("calcium_balance", CALCIUM_PARTS)
EGG_LINE_PANELS = balanced("egg_line", tuple(EGG_LINE))
CYCLE_GRAPHS = balanced("cycle_hormones", CYCLE_HORMONES)
TESTIS_PANELS = balanced("testis_cases", tuple(TESTIS_CASES))
