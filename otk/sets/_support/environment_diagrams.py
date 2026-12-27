"""What the climate, pond, haemoglobin, shivering and animal-behaviour plates show.

Drawn by ``otk.pictures.environment_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .process_diagrams import marked

#: Rounded, typical months from January: (mean temperature in C, rain in mm).
CLIMATES = {
    "rainforest": ((26, 26, 27, 27, 27, 27, 26, 26, 26, 26, 26, 26),
                   (290, 280, 310, 300, 250, 190, 180, 200, 230, 280, 300, 310)),
    "desert": ((13, 15, 19, 24, 29, 33, 34, 34, 31, 26, 19, 14), (4, 3, 5, 2, 1, 0, 0, 0, 0, 1, 3, 4)),
    "tundra": ((-26, -27, -25, -17, -6, 2, 6, 5, 0, -9, -19, -24), (6, 5, 5, 6, 7, 11, 24, 26, 18, 13, 8, 6)),
    "deciduous": ((0, 1, 6, 12, 18, 22, 25, 24, 20, 14, 7, 2), (80, 75, 95, 90, 100, 95, 105, 100, 85, 80, 85, 85)),
}

PONDS = ("clear", "feeding", "bloom", "rotting")
HAEMOGLOBINS = ("oxygen", "monoxide", "dioxide", "empty")
SHIVER_PARTS = ("skin", "sensory_nerve", "hypothalamus", "muscle")
BEHAVIOURS = ("ducklings", "scarecrow", "toad", "web")

CLIMATE_PANELS = marked("climate_graphs", tuple(CLIMATES))
POND_PANELS = marked("pond_changes", PONDS)
HAEMOGLOBIN_PANELS = marked("haemoglobin_gases", HAEMOGLOBINS)
SHIVER_PLATES = marked("shiver_path", SHIVER_PARTS)
BEHAVIOUR_PANELS = marked("animal_behaviour", BEHAVIOURS)
