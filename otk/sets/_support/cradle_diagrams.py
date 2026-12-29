"""What the chromosome-set, first-week, egg, womb and early-embryo plates show.

Drawn by ``otk.pictures.cradle_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Cells of an animal with 2n = 4: (sets of chromosomes, chromatids each, homologues paired).
SETS = {"leydig": (2, 1, False), "spermatocyte": (2, 2, True), "polar_body": (1, 2, False), "sperm_cell": (1, 1, False)}
#: Moments of the first week.
WEEK = {"cilia": "egg moved along", "follicle": "sperm among follicle cells", "granules": "coat hardens", "blastocyst": "outer cells make hCG"}
EGG = ("amnion", "allantois", "yolk_sac", "chorion")
WOMB = ("chorion", "amnion", "yolk_sac", "cord")
#: Steps of the early embryo, in order.
STEPS = {"cleavage": 1, "blastula": 2, "gastrula": 3, "neurula": 4}

SET_PANELS = balanced("cell_sets", tuple(SETS))
WEEK_PANELS = balanced("first_week", tuple(WEEK))
EGG_PLATES = balanced("egg_membranes", EGG)
WOMB_PLATES = balanced("womb_membranes", WOMB)
EARLY_PANELS = balanced("early_steps", tuple(STEPS))
