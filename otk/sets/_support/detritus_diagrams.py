"""What the feeding, partner, snail-barrier, learning and chromosome-mixing plates show.

Drawn by ``otk.pictures.detritus_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

EATERS = {"worm": "swallows dead leaves", "mushroom": "digests dead wood outside its body", "caterpillar": "eats living leaves", "hawk": "hunts living animals"}
#: Pairs: effect on the (first, second) living thing.
PARTNERS = {"bee": ("+", "+"), "orchid": ("+", "0"), "dodder": ("+", "-"), "crowd": ("-", "-")}
BARRIERS = {"sea": "it cannot get there by itself", "stork": "it is eaten there", "frost": "the water is too cold", "bare": "there is nothing to eat"}
#: Practice: (what is measured, first try, last try), in percent of the most seen.
LEARNINGS = {"fade": ("snail pulls in at a tap", 95, 12), "pair": ("dog drools at a bell", 5, 92), "maze": ("rat takes wrong turns", 90, 8), "reflex": ("pupil shrinks in light", 92, 92)}
#: Cells: (parents' colours of the long chromosomes, of the short ones).
MIXES = {"body": ("mp", "mp"), "mixed": ("m", "p"), "alike": ("m", "m"), "faulty": ("mp", "p")}

EATER_PANELS = balanced("detritus_eaters", tuple(EATERS))
PARTNER_PANELS = balanced("forest_partners", tuple(PARTNERS))
BARRIER_PANELS = balanced("snail_barriers", tuple(BARRIERS))
LEARNING_PANELS = balanced("four_learnings", tuple(LEARNINGS))
MIX_PANELS = balanced("mixing_or_not", tuple(MIXES))
