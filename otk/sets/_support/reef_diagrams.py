"""What the age-table, reef-neighbour, food-chain poison, enriched-water and wolf plates show.

Drawn by ``otk.pictures.reef_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Animals of 100 still alive at ages 0 to 5.
AGE_TABLES = {"paper": (100, 80, 60, 40, 20, 0), "late": (100, 98, 95, 88, 60, 0), "early": (100, 22, 14, 9, 5, 0), "halving": (100, 50, 25, 12, 6, 3)}
NEIGHBOURS = ("seaweed", "clownfish", "remora", "starfish")
CHAIN = ("plankton", "small_fish", "big_fish", "bird")
WATER_STEPS = ("nutrients", "bloom", "decay", "fish_kill")
#: Where deer numbers stand: (deer, food left), as shares of the most.
WOLF_YEARS = {"before": (0.32, 0.86), "boom": (0.7, 0.62), "peak": (1.0, 0.34), "crash": (0.4, 0.14)}

AGE_TABLE_PANELS = balanced("age_tables", tuple(AGE_TABLES))
NEIGHBOUR_PANELS = balanced("reef_neighbours", NEIGHBOURS)
CHAIN_PLATES = balanced("chain_poison", CHAIN)
WATER_STEP_PANELS = balanced("enriched_water", WATER_STEPS)
WOLF_PLATES = balanced("wolves_removed", tuple(WOLF_YEARS))
