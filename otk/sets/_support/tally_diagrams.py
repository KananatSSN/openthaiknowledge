"""What the prokaryote, fungus, population-limit, marked-frog and habitat-size plates show.

Drawn by ``otk.pictures.tally_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PROKARYOTES = ("mycoplasma", "gram_positive", "gram_negative", "archaeon")
FUNGI = ("truffle", "smut", "bread_mould", "chytrid")
LIMITS = ("deer_food", "flood", "storm", "spray")
#: Frogs: (marked first, caught again, of those marked).
RECAPTURES = {"paper": (40, 30, 12), "many_marked": (40, 30, 20), "few_marked": (40, 30, 5), "small_catch": (40, 20, 10)}
#: Numbers over time: (size at the start, sizes the place can hold in turn).
HABITATS = {"rises": (15, (80,)), "falls": (110, (60,)), "drops": (20, (90, 45)), "empty": (70, (0,))}

PROKARYOTE_PANELS = balanced("prokaryote_covers", PROKARYOTES)
FUNGUS_PANELS = balanced("fungus_spores", FUNGI)
LIMIT_PANELS = balanced("population_limits", LIMITS)
RECAPTURE_PANELS = balanced("marked_frogs", tuple(RECAPTURES))
HABITAT_PANELS = balanced("habitat_limits", tuple(HABITATS))
