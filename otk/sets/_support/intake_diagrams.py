"""What the stomach-wall, insect-gut, enzyme-organ, blood-gas and lung-oxygen plates show.

Drawn by ``otk.pictures.intake_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Stomach walls: (mucus thick, bacteria there, acid pumped).
WALLS = {"painkiller": (False, False, True), "usual": (True, False, True), "bacteria": (False, True, True), "pump_stopped": (True, False, False)}
INSECT_GUT = ("crop", "proventriculus", "midgut", "tubules")
ORGANS = ("salivary", "stomach", "pancreas", "liver")
#: Arterial blood: (carbon dioxide, oxygen), in mmHg.
GASES = {"running": (48, 96), "rest": (40, 98), "mountain": (28, 50), "overbreathing": (22, 106)}
LUNG = ("outside", "alveolus", "arriving", "leaving")

WALL_PANELS = balanced("stomach_walls", tuple(WALLS))
INSECT_GUT_PLATES = balanced("insect_gut", INSECT_GUT)
ORGAN_PLATES = balanced("enzyme_organs", ORGANS)
GAS_PANELS = balanced("blood_gas_dials", tuple(GASES))
LUNG_PLATES = balanced("lung_oxygen", LUNG)
