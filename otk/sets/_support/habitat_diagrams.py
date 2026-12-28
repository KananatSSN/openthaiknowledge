"""What the spacing, food-ladder, forest-fire, forest-plot and biome plates show.

Drawn by ``otk.pictures.habitat_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

import math

from .molecule_diagrams import balanced

SPACINGS = ("penguins", "elephants", "dandelions", "stream_trees")
#: Member of the wetland: (feeding level, substance X in its body, ppm).
WETLAND = {"algae": (1, 0.04), "snail": (2, 0.5), "small_fish": (3, 3), "stork": (4, 25)}
FIRE_SCENES = ("burnt_soil", "new_lava", "packed_fuel", "open_forest")
#: Forest: trees of each of four species, as the paper's table prints areas A to D.
FORESTS = {"even": (20, 20, 20, 20), "graded": (40, 30, 20, 10), "ruled": (65, 20, 10, 5), "three_kinds": (80, 30, 10, 0)}
#: Biome: (mean temperature, °C; rain in a year, mm).
BIOMES = {"rain_forest": (27, 2600), "savanna": (25, 900), "leaf_fall": (11, 1000), "grassland": (9, 500)}


def shannon(counts) -> float:
    """Shannon's index of diversity."""
    total = sum(counts)
    return -sum(n / total * math.log(n / total) for n in counts if n)


SPACING_PANELS = balanced("spread_maps", SPACINGS)
WETLAND_PLATES = balanced("food_ladder", tuple(WETLAND))
FIRE_PANELS = balanced("forest_fires", FIRE_SCENES)
FOREST_PANELS = balanced("forest_plots", tuple(FORESTS))
BIOME_PANELS = balanced("biome_views", tuple(BIOMES))
