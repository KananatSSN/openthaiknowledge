"""What the nephron-handling, collecting-duct and plasma-filtrate-urine plates show.

Drawn by ``otk.pictures.kidney_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Handling by a nephron: (dots filtered, dots taken back) out of six that arrive.
HANDLING = {"not_filtered": (0, 0), "all_taken_back": (4, 4), "part_taken_back": (4, 2), "none_taken_back": (4, 0)}
DUCT_PARTS = ("receptor", "vesicle", "channel", "blood")
#: Substance: concentration in (plasma, filtrate, urine), with plasma = 1.
FLUID_LEVELS = {"protein": (1, 0, 0), "glucose": (1, 1, 0), "sodium": (1, 1, 0.9), "creatinine": (1, 1, 80)}

HANDLING_PANELS = balanced("nephron_handling", tuple(HANDLING))
DUCT_PLATES = balanced("collecting_duct", DUCT_PARTS)
FLUID_PANELS = balanced("fluid_levels", tuple(FLUID_LEVELS))
