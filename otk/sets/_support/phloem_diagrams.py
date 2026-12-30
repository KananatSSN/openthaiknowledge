"""What the root-and-stem, wet-leaf, thickening, temperature-curve and water-tissue plates show.

Drawn by ``otk.pictures.phloem_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Young organs: (organ, seed leaves, what lies in the middle, how the veins are set).
CUTS = {"mono_root": ("root", 1, "pith", "many arms in a ring"), "di_root": ("root", 2, "xylem star", "four arms"), "mono_stem": ("stem", 1, "ground tissue", "bundles scattered"), "di_stem": ("stem", 2, "pith", "bundles in one ring")}
#: Leaves: (thickness of the cuticle, where the pores are, size of the air spaces).
LEAVES = {"floating": ("thin", "top", "large"), "sunk": ("thin", "none", "large"), "land": ("medium", "bottom", "small"), "desert": ("thick", "pits below", "small")}
GROWTHS = {"wider": "the cambium adds rings", "bud": "a side bud opens", "sprout": "a root leaves the seed", "fading": "an old leaf turns yellow"}
#: Plants: temperature in degrees Celsius at which each makes sugar fastest.
CURVES = {"cool": 15, "mild": 25, "warm": 35, "hot": 43}
#: Cells of the water-carrying tissue: (alive when ripe, what it does).
WOOD = {"vessel": (False, "wide pipe"), "tracheid": (False, "narrow pipe with tapered ends"), "fibre": (False, "thick-walled support"), "store": (True, "stores food")}

CUT_PANELS = balanced("root_and_stem_cuts", tuple(CUTS))
LEAF_PANELS = balanced("wet_and_dry_leaf", tuple(LEAVES))
GROWTH_PANELS = balanced("growing_wider", tuple(GROWTHS))
CURVE_PANELS = balanced("warming_curves", tuple(CURVES))
WOOD_PLATES = balanced("water_pipe_walls", tuple(WOOD))
