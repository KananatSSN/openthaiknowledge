"""What the skeleton, disguised-stem, cell-wall, root-origin and pore plates show.

Drawn by ``otk.pictures.disguise_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Bodies: (what holds them up, has a backbone?).
FRAMES = {"star": ("plates under the skin", False), "beetle": ("hard shell that is shed", False), "worm": ("fluid under pressure", False), "fish": ("bones inside", True)}
#: Plant parts: (organ it grew from, new job).
GUISES = {"float": ("stem", "holds air to float"), "thorn": ("stem", "keeps animals off"), "hook": ("stem", "holds on to a support"), "tuber": ("root", "stores starch")}
#: Plant cells: (wall as a share of the cell's half width in %, what tells it apart).
WALLS = {"green": (5, "chloroplasts"), "cork": (11, "empty, waxy brick"), "fibre": (42, "long and narrow"), "stone": (68, "branching pits")}
#: Roots: where each grew from.
ORIGINS = {"side": "pericycle of an older root", "prop": "node of the stem", "bundle": "base of the stem", "hair": "skin cell of the root"}
#: Leaf slices: (height of the pore: 0 with the skin, + above, - below; hairs over it?).
PORES = {"level": (0, False), "raised": (1, False), "sunk": (-1, False), "pit": (-2, True)}

FRAME_PANELS = balanced("four_ways_to_hold_a_body", tuple(FRAMES))
GUISE_PANELS = balanced("stems_in_disguise", tuple(GUISES))
WALL_PANELS = balanced("four_walls_by_thickness", tuple(WALLS))
ORIGIN_PANELS = balanced("where_roots_start", tuple(ORIGINS))
PORE_PANELS = balanced("pores_above_and_below", tuple(PORES))
