"""What the cell-sorting, glucose, blot, sprouting-seed and food-test plates show.

Drawn by ``otk.pictures.assay_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Cells of a fish testis on the glow scale, which follows the DNA in each cell.
SORTED = {"sperm": 200, "resting": 400, "copying": 600, "paired": 800}
#: Tubes at the end: (glucose, pyruvate, lactate), where 1 is the glucose put in.
TUBES = {"cytosol": (0.6, 0.8, 0.0), "lactate": (0.0, 0.05, 1.95), "blocked": (1.0, 0.0, 0.0), "mitochondria": (0.0, 0.0, 0.0)}
#: Marker proteins and how strongly each lane shows them.
MARKERS = ("HSP90", "Na/K pump", "histone", "keratin")
LANES = {"cytosol": (1.0, 0.25, 0.0, 0.0), "membrane": (0.2, 1.0, 0.0, 0.0), "dna": (0.0, 0.0, 1.0, 0.0), "skeleton": (0.0, 0.0, 0.0, 1.0)}
#: Tubes of sprouting beans: (temperature, minutes until the dye turns yellow).
SPROUTS = {"cold": (5, 36), "room": (25, 18), "warm": (45, 4), "hot": (60, 14)}
#: Results of Benedict, biuret and paper tests.
RESULTS = {"glycoprotein": (True, True, False), "protein": (False, True, False), "sugar": (True, False, False), "oil": (False, False, True)}

SORTED_PLATES = balanced("sorted_fish_cells", tuple(SORTED))
TUBE_PANELS = balanced("glucose_tube_curves", tuple(TUBES))
LANE_PLATES = balanced("blot_of_cell_parts", tuple(LANES))
SPROUT_PANELS = balanced("sprouting_bean_tubes", tuple(SPROUTS))
RESULT_PANELS = balanced("three_food_tests", tuple(RESULTS))
