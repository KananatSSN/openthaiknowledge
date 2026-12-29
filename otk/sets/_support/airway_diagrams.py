"""What the breathing-animal, swallowing, bird-lung, air-sac and fish-blood plates show.

Drawn by ``otk.pictures.airway_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

BREATHERS = ("frog", "tadpole", "grasshopper", "earthworm")
SWALLOW = ("saliva_gland", "gullet", "sphincter", "stomach")
BIRD_AIR = ("windpipe", "back_sacs", "lung", "front_sacs")
#: Air sacs: (oxygen molecules in the air, wall in pixels, folds).
AIR_SACS = {"healthy": (12, 9, 7), "high_place": (4, 9, 7), "thick_wall": (12, 30, 7), "few_folds": (12, 9, 1)}
FISH_BLOOD = ("heart", "to_gills", "from_gills", "body_vein")

BREATHER_PANELS = balanced("breathing_animals", BREATHERS)
SWALLOW_PLATES = balanced("swallowing_path", SWALLOW)
BIRD_PLATES = balanced("bird_air_path", BIRD_AIR)
AIR_SAC_PANELS = balanced("air_sac_states", tuple(AIR_SACS))
FISH_PLATES = balanced("fish_blood_path", FISH_BLOOD)
