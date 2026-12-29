"""What the nephron, excretory-organ, water-balance, eye and receptor plates show.

Drawn by ``otk.pictures.filter_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

NEPHRON = ("glomerulus", "proximal", "ascending", "collecting")
EXCRETORY = ("flame_cell", "funnel", "malpighian", "kidney_tubule")
#: Collecting ducts: (ADH drawn, water channels in the wall, urine in the cup from 0 to 10).
WATER_STATES = {"usual": (4, 3, 5), "desert": (8, 6, 2), "drank_much": (0, 0, 9), "no_answer": (8, 0, 9)}
EYE = ("fovea", "blind_spot", "iris", "lens")
RECEPTORS = ("hair_cell", "taste_cell", "rod_cell", "warm_ending")

NEPHRON_PLATES = balanced("nephron_parts", NEPHRON)
EXCRETORY_PANELS = balanced("excretory_organs", EXCRETORY)
WATER_PANELS = balanced("water_and_adh", tuple(WATER_STATES))
EYE_PLATES = balanced("eye_parts", EYE)
RECEPTOR_PANELS = balanced("receptor_cells", RECEPTORS)
