"""What the root, cell-wall, stem, organ and phloem plates show.

Drawn by ``otk.pictures.tissue_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .process_diagrams import marked

ROOT_GROWTH = ("apical_meristem", "vascular_cambium", "cork_cambium", "root_cap")
WALL_CELLS = ("collenchyma", "fiber", "vessel", "parenchyma")
STEM_PARTS = ("collenchyma", "fiber", "vessel", "pith")
ORGANS = ("stem", "leaf", "fruit", "seed")
PHLOEM_CELLS = ("sieve_tube", "companion", "parenchyma", "vessel")

ROOT_PLATES = marked("root_growth", ROOT_GROWTH)
WALL_PANELS = marked("cell_walls", WALL_CELLS)
STEM_SECTORS = marked("stem_strength", STEM_PARTS)
ORGAN_PANELS = marked("organ_sections", ORGANS)
PHLOEM_PLATES = marked("phloem_cells", PHLOEM_CELLS)
