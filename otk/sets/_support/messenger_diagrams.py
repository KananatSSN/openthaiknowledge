"""What the gland-map, waiting-receptor, evening-sugar, sugar-map and tadpole plates show.

Drawn by ``otk.pictures.messenger_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SENDERS = {"pineal": "melatonin", "front": "endorphin", "back": "oxytocin", "thyroid": "calcitonin"}
#: Receptors: (place, messenger that fits).
WAITING = {"surface": ("cell membrane, passing the word inside", "polypeptide hormone"), "fluid": ("cytosol", "cortisol"), "nucleus": ("on the DNA", "thyroxine"), "gate": ("cell membrane, as a gate for ions", "nerve messenger")}
#: Blood sugar every two hours from 18.00 to 06.00.
EVENINGS = {"usual": (100, 165, 123, 96, 98, 100, 100), "diabetes": (180, 290, 280, 262, 240, 220, 204), "snack": (100, 165, 123, 98, 160, 120, 100), "no_supper": (96, 94, 92, 90, 90, 88, 88)}
SUGAR_MAP = {"gut": "takes sugar in from food", "pancreas": "sends insulin", "muscle": "draws sugar from the blood into its cells", "liver": "stores sugar as glycogen"}
ANSWERS = {"tail": "cells digest themselves", "leg": "cells divide and build bone", "gut": "shortens for eating meat", "lung": "grows for breathing air"}

SENDER_PLATES = balanced("four_messenger_glands", tuple(SENDERS))
WAITING_PLATES = balanced("where_the_receptor_waits", tuple(WAITING))
EVENING_PANELS = balanced("sugar_through_the_night", tuple(EVENINGS))
SUGAR_MAP_PLATES = balanced("sugar_after_a_meal", tuple(SUGAR_MAP))
ANSWER_PLATES = balanced("thyroxine_in_one_tadpole", tuple(ANSWERS))
