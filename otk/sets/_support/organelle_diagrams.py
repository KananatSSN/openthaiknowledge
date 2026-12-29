"""What the cell-plan, organelle-mix, chromosome-line-up, plant-cell and ploidy plates show.

Drawn by ``otk.pictures.organelle_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

CELL_PLANS = ("bacterium", "animal", "plant", "yeast")
#: Cell: how many of each organelle is drawn (rough ER sheets, Golgi stacks, smooth ER, mitochondria, lysosomes).
ORGANELLE_MIXES = {"enzyme_maker": (6, 2, 0, 4, 1), "steroid_maker": (0, 1, 6, 5, 1),
                   "mover": (0, 0, 1, 15, 0), "engulfer": (1, 1, 0, 4, 13)}
LINEUPS = ("prophase1", "metaphase1", "metaphase2", "mitosis")
PLANT_CELLS = ("fibre", "sieve_tube", "companion", "guard")
#: Cell of a flowering plant with n = 5: (chromosomes, bivalents).
HAPLOID = 5
PLOIDIES = {"root_tip": (10, 0), "endosperm": (15, 0), "megasporocyte": (10, 5), "microspore": (5, 0)}

PLAN_PANELS = balanced("cell_plans", CELL_PLANS)
MIX_PANELS = balanced("organelle_mix", tuple(ORGANELLE_MIXES))
LINEUP_PANELS = balanced("lineups", LINEUPS)
PLANT_CELL_PANELS = balanced("plant_cell_jobs", PLANT_CELLS)
PLOIDY_PANELS = balanced("ploidy_cells", tuple(PLOIDIES))
