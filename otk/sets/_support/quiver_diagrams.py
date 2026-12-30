"""What the heart-trace, mimosa, growth-signal, spray, stomata-height and brainstem plates show.

Drawn by ``otk.pictures.quiver_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Heart trace: (small first waves, tall beats) in the same six seconds.
TRACES = {"calm": (6, 6), "excited": (10, 10), "lost": (0, 3), "blocked": (6, 4)}
MIMOSA = {"joint": "swollen base that bends the leaf stalk", "lower": "cells that lost water and went soft", "upper": "cells still full of water", "leaflet": "folded blades"}
#: Bending: (signal, does the way of bending depend on where the signal comes from).
SIGNALS = {"pull": ("gravity", True), "wet": ("water", True), "sun": ("light", True), "warm": ("warmth", False)}
SPRAYS = {"cutting": ("auxin", "roots grow from the cut stem"), "dwarf": ("gibberellin", "the stem grows long"), "leaf": ("cytokinin", "the leaf stays green"), "seed": ("abscisic acid", "the seed does not sprout")}
#: Stomata: (height of the pore against the leaf face, hairs over it).
HEIGHTS = {"raised": (1, False), "level": (0, False), "sunken": (-1, False), "hairy": (-1, True)}
#: Cut across the brainstem: what breathing does afterwards.
CUTS = {"high": "regular", "middle": "long breaths held in", "low": "irregular gasps", "below": "stops"}

TRACE_PANELS = balanced("four_heart_traces", tuple(TRACES))
MIMOSA_PLATES = balanced("mimosa_joint", tuple(MIMOSA))
SIGNAL_PANELS = balanced("bent_by_which_signal", tuple(SIGNALS))
SPRAY_PANELS = balanced("four_sprays", tuple(SPRAYS))
HEIGHT_PANELS = balanced("stomata_heights", tuple(HEIGHTS))
CUT_PANELS = balanced("cuts_in_the_brainstem", tuple(CUTS))
