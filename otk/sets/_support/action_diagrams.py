"""What the cell-movement, gut-movement, cross-bridge, thyroid and hormone-axis plates show.

Drawn by ``otk.pictures.action_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SWIMMERS = ("sperm", "paramecium", "bacterium", "amoeba")
GUT_MOVES = ("peristalsis", "segmentation", "shortening", "rest")
#: Myosin head: (what it carries, is it on actin?).
BRIDGES = {"rigor": ("nothing", True), "released": ("ATP", False), "cocked": ("ADP + Pi", False), "stroke": ("ADP", True)}
THYROID_PARTS = ("follicle_cell", "colloid", "c_cell", "capillary")
#: Fault: (TRH, TSH, thyroxine), healthy = 100.
AXIS_FAULTS = {"hypothalamus": (15, 25, 30), "pituitary": (180, 15, 25), "thyroid": (175, 200, 15), "thyroid_overactive": (20, 10, 210)}

SWIMMER_PANELS = balanced("cell_swimmers", SWIMMERS)
GUT_MOVE_PANELS = balanced("gut_movements", GUT_MOVES)
BRIDGE_PANELS = balanced("cross_bridges", tuple(BRIDGES))
THYROID_PLATES = balanced("thyroid_tissue", THYROID_PARTS)
AXIS_PANELS = balanced("hormone_axis", tuple(AXIS_FAULTS))
