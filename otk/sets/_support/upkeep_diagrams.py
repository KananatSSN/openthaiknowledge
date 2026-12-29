"""What the food-test, enzyme-place, reaction, breath-sensor, clot and blood-loss plates show.

Drawn by ``otk.pictures.upkeep_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Foods: (iodine turns blue-black, biuret turns violet, a clear spot stays on paper).
FOODS = {"starch": (True, False, False), "protein": (False, True, False), "fat": (False, False, True), "water": (False, False, False)}
SPLITS = {"mouth": "starch, first cut", "stomach": "protein", "pancreas": "starch, juice into the gut", "villus": "table sugar"}
REACTIONS = {"hydrolysis": "water goes in, a bond breaks", "condensation": "a bond forms, water comes out", "combustion": "oxygen and flame", "transfer": "electrons change hands"}
SENSORS = {"medulla": "feels acid in the brain's own fluid", "pons": "smooths the rhythm", "carotid": "feels blood gases in an artery", "diaphragm": "muscle that pulls air in"}
STEPS = {"narrow": 1, "plug": 2, "net": 3, "mend": 4}
#: Drives: (heart beats fast, vessel is narrow).
DRIVES = {"bleeding": (True, True), "running": (True, False), "diving": (False, True), "resting": (False, False)}

FOOD_PANELS = balanced("food_test_tubes", tuple(FOODS))
SPLIT_PANELS = balanced("sugar_splitters", tuple(SPLITS))
REACTION_PANELS = balanced("reaction_kinds", tuple(REACTIONS))
SENSOR_PLATES = balanced("breath_sensors", tuple(SENSORS))
CLOT_PANELS = balanced("clot_steps", tuple(STEPS))
DRIVE_PANELS = balanced("heart_and_vessel", tuple(DRIVES))
