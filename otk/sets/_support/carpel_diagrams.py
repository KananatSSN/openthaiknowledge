"""What the plant life-cycle, ovule, fruit, plant-hormone and plant-response plates show.

Drawn by ``otk.pictures.carpel_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Arrows of the plant life cycle: (process, sets of chromosomes before, after).
CYCLE = {"halve": ("meiosis", 2, 1), "sprout": ("mitosis builds the small plant", 1, 1), "make": ("mitosis makes sex cells", 1, 1), "join": ("fertilization", 1, 2)}
#: Inside an ovule: what becomes of each part.
OVULE = {"egg": "joins a sperm and becomes the embryo", "polar": "joins a sperm and becomes the food store", "coat": "becomes the seed coat", "tube": "brings the sperm in"}
#: Flowers and fruits: (flowers used, ovaries in each flower, seeds in each ovary).
FRUITS = {"simple": (1, 1, 1), "aggregate": (1, 10, 1), "multiple": (10, 1, 1), "pod": (1, 1, 5)}
#: Treated plants beside plain ones: what the substance does.
HORMONES = {"cytokinin": "side buds sprout and leaves stay green", "auxin": "roots grow from the cutting", "gibberellin": "stem grows very long", "ethylene": "fruit ripens"}
#: Plant movements: (plant, what sets it off).
MOVES = {"tendril": ("passion flower", "touch"), "trap": ("Venus flytrap", "touch"), "window": ("seedling", "light"), "root": ("seedling on its side", "gravity")}

CYCLE_PLATES = balanced("round_the_plant_life_cycle", tuple(CYCLE))
OVULE_PLATES = balanced("ovule_as_the_tube_arrives", tuple(OVULE))
FRUIT_PANELS = balanced("from_flower_to_four_fruits", tuple(FRUITS))
HORMONE_PANELS = balanced("plain_and_treated_plants", tuple(HORMONES))
MOVE_PANELS = balanced("what_makes_plants_move", tuple(MOVES))
