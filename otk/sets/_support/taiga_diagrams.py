"""What the tree-shape, lake, growth, survivor, bare-rock and yearly-growth plates show.

Drawn by ``otk.pictures.taiga_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

TREES = {"spruce": ("taiga", "narrow cone that sheds snow"), "acacia": ("savanna", "flat top above browsing mouths"), "kapok": ("rainforest", "tall trunk on wide buttress roots"), "willow": ("tundra", "low mat under the wind")}
LAKE = {"shore": "rooted plants in shallow light", "open": "sunlit open water full of plankton", "deep": "dark water below the light", "bed": "mud where dead matter gathers"}
#: Heads counted at six equal steps of time.
GROWTH = {"doubling": (2, 4, 8, 16, 32, 64), "steady": (4, 16, 28, 40, 52, 64), "levelling": (3, 9, 24, 42, 49, 50), "crash": (4, 12, 36, 60, 14, 6)}
#: Of ten young, how many still live at four equal ages.
ALIVE = {"cared": (10, 10, 9, 8), "even": (10, 7, 5, 3), "scattered": (10, 2, 1, 1), "stepped": (10, 5, 5, 0)}
STAGES = {"crust": "lichens and mosses on bare rock", "grass": "grasses and herbs on thin soil", "bush": "shrubs shade out the grass", "forest": "shade-bearing trees that stay"}
#: Ecosystems: (area in million square kilometres, grams made on each square metre in a year).
YIELDS = {"ocean": (332.0, 125), "forest": (17.0, 2200), "reef": (0.6, 2500), "savanna": (15.0, 900)}

TREE_PANELS = balanced("four_tree_shapes", tuple(TREES))
LAKE_PLATES = balanced("lake_cut_open", tuple(LAKE))
GROWTH_PANELS = balanced("four_growth_counts", tuple(GROWTH))
ALIVE_PANELS = balanced("ten_young_over_time", tuple(ALIVE))
ROCK_PLATES = balanced("bare_rock_to_forest", tuple(STAGES))
YIELD_PANELS = balanced("area_and_rate_bars", tuple(YIELDS))
