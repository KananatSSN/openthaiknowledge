"""What the inflamed-skin, immune-cell and antibody-level plates show.

Drawn by ``otk.pictures.defence_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SKIN_PARTS = ("skin", "mast_cell", "neutrophil", "macrophage")
IMMUNE_CELLS = ("cytotoxic_t", "helper_t", "plasma_cell", "phagocyte")
#: Antibody in the blood, per cent of the highest, at weeks 0 to 10. The injection is at week 1, a second at week 5.
ANTIBODY_CURVES = {"one_vaccine": (0, 0, 6, 22, 26, 20, 15, 12, 10, 8, 7), "two_vaccines": (0, 0, 6, 22, 26, 20, 74, 100, 96, 90, 85),
                   "antiserum": (0, 60, 44, 30, 19, 12, 7, 4, 2, 1, 0), "salt_water": (0,) * 11}

SKIN_PLATES = balanced("inflamed_skin", SKIN_PARTS)
IMMUNE_PANELS = balanced("immune_cells", IMMUNE_CELLS)
ANTIBODY_GRAPHS = balanced("antibody_levels", tuple(ANTIBODY_CURVES))
