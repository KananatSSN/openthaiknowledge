"""What the guard-cell, root-wall and aphid plates show.

Drawn by ``otk.pictures.parch_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Pairs of guard cells: (pore open, stress hormone present, potassium moving in +1, out -1, still 0).
PORES = {"filling": (True, False, 1), "closing": (True, True, -1), "shut": (False, True, 0), "deaf": (True, True, 0)}
WALLS = {"hair": "first cell to meet soil water", "wall_path": "water inside the walls", "strip": "band of lignin and suberin", "pericycle": "makes side roots"}
APHID = {"sieve": "sweet sap under pressure", "wood": "water and minerals under pull", "drop": "sugar the insect cannot use", "skin": "cover with no sap"}

PORE_PANELS = balanced("guard_cell_states", tuple(PORES))
WALL_PLATES = balanced("root_water_walls", tuple(WALLS))
APHID_PLATES = balanced("aphid_meal", tuple(APHID))
