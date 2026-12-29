"""What the gill, blood-pH, breathing-pattern, bird-lung and blood-system plates show.

Drawn by ``otk.pictures.breath_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Gill: (water in, water out, blood in, blood out) in mmHg, and whether the two streams run opposite ways.
GILLS = {"normal": ((150, 30, 20, 140), True), "reversed": ((150, 85, 20, 85), False),
         "poor_water": ((80, 28, 20, 72), True), "thick_gill": ((150, 110, 20, 60), True)}
#: Blood pH every minute for ten minutes; the change of breathing starts at minute 2.
PH_CURVES = {"fast_deep": (7.40, 7.40, 7.40, 7.47, 7.52, 7.55, 7.57, 7.58, 7.59, 7.59, 7.59),
             "fast_then_normal": (7.40, 7.40, 7.40, 7.47, 7.52, 7.55, 7.50, 7.45, 7.42, 7.41, 7.40),
             "quiet": (7.40,) * 11,
             "too_shallow": (7.40, 7.40, 7.40, 7.36, 7.33, 7.30, 7.28, 7.27, 7.26, 7.26, 7.26)}
DEAD_SPACE = 150
#: Breathing: (tidal volume in mL, breaths a minute). Every one moves 6,000 mL of air a minute.
BREATHING = {"normal": (500, 12), "shallow": (250, 24), "deep": (1000, 6), "panting": (150, 40)}
BIRD_AIRWAY = ("windpipe", "rear_sacs", "lung", "front_sacs")
#: Animal: (heart?, closed vessels with capillaries?, heart chambers).
BLOOD_SYSTEMS = {"shrimp": (True, False, 1), "fish": (True, True, 2), "earthworm": (True, True, 5), "planaria": (False, False, 0)}

GILL_PANELS = balanced("gill_oxygen", tuple(GILLS))
PH_GRAPHS = balanced("blood_ph", tuple(PH_CURVES))
BREATHING_PANELS = balanced("breathing_patterns", tuple(BREATHING))
BIRD_PLATES = balanced("bird_airway", BIRD_AIRWAY)
SYSTEM_PANELS = balanced("blood_systems", tuple(BLOOD_SYSTEMS))
