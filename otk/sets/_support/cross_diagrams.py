"""What the fruit, two-gene flower, flower-ratio and fly plates show: the offspring of a cross.

Drawn by ``otk.pictures.cross_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Eight offspring of a test cross: how many are (shape, colour).
FRUITS = {
    "all_alike": {("round", "red"): 8},
    "two_shapes": {("round", "red"): 4, ("long", "red"): 4},
    "two_colours": {("round", "red"): 4, ("round", "yellow"): 4},
    "four_kinds": {("round", "red"): 2, ("round", "yellow"): 2, ("long", "red"): 2, ("long", "yellow"): 2},
}
#: Sixteen offspring of AaBb x AaBb: how many flowers are (purple, pink, white).
GRIDS = {"either_gene": (15, 0, 1), "both_genes": (9, 0, 7), "aa_hides": (9, 3, 4), "a_hides": (12, 3, 1)}
#: Four offspring of a one-gene cross: how many flowers are (red, pink, white).
RATIOS = {"incomplete_self": (1, 2, 1), "complete_self": (3, 0, 1), "test_cross": (2, 0, 2), "back_cross": (2, 2, 0)}
#: Twelve adult flies: how many have (curly, straight) wings.
FLIES = {"two_to_one": (8, 4), "three_to_one": (9, 3), "one_to_one": (6, 6), "all_straight": (0, 12)}

FRUIT_PANELS = balanced("fruit_test_cross", tuple(FRUITS))
GRID_PANELS = balanced("two_gene_flowers", tuple(GRIDS))
RATIO_PANELS = balanced("flower_ratios", tuple(RATIOS))
FLY_PANELS = balanced("curly_flies", tuple(FLIES))
