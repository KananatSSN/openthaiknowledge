"""What the meeting, self-feeder, food-line, role, look-alike, bare-rock and lesson plates show.

Drawn by ``otk.pictures.glade_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Meetings: (same species, what both want or who gains).
MEETINGS = {"peafowl": (True, "a mate"), "leftovers": (False, "one gains, one unharmed"), "snakes": (False, "the same food"), "hornbills": (True, "a nest hole")}
#: Living things: (energy from, gives off oxygen).
FEEDERS = {"leaf": ("light", True), "purple": ("light", False), "vent": ("inorganic chemicals", False), "mushroom": ("dead matter", False)}
CHAINS = {"litter": "dead leaves", "field": "living grass", "pond": "algae", "store": "grain"}
ROLES = {"mosquito": ("host", "parasite", "vector"), "tapeworm": ("parasite",), "carp": ("host",), "koel": ("brood parasite",)}
#: Butterflies of the same look: (bad tasting, tasty).
LOOKS = {"many_bad": (9, 3), "even": (6, 6), "few_bad": (3, 9), "none_bad": (0, 12)}
ROCK = {"lichen": 1, "moss": 2, "shrub": 3, "forest": 4}
LESSONS = {"sticks": "stops heeding a harmless sight", "ducklings": "follows the first thing seen", "bad_meal": "links a sight with a result", "gape": "opens the beak untaught"}

MEETING_PANELS = balanced("who_meets_whom", tuple(MEETINGS))
FEEDER_PANELS = balanced("self_feeders", tuple(FEEDERS))
CHAIN_PANELS = balanced("food_lines", tuple(CHAINS))
ROLE_PANELS = balanced("four_roles", tuple(ROLES))
LOOK_PANELS = balanced("look_alikes", tuple(LOOKS))
ROCK_PANELS = balanced("bare_rock_years", tuple(ROCK))
LESSON_PANELS = balanced("bird_lessons", tuple(LESSONS))
