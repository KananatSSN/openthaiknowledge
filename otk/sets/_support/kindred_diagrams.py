"""What the spore-bearer, ovule, sporophyll, embryo-opening and blood-pigment plates show.

Drawn by ``otk.pictures.kindred_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

BEARERS = ("psilotum", "equisetum", "lycopodium", "selaginella")
OVULES = ("fern", "spike_moss", "pine", "flower")
SPOROPHYLLS = ("ovule_scale", "pollen_scale", "stamen", "carpel")
#: Embryos: (cell layers, what the first opening becomes).
OPENINGS = {"protostome": (3, "mouth"), "deuterostome": (3, "anus"), "two_layers": (2, "only opening"), "no_gut": (1, "none")}
BLOODS = ("bee", "snail", "earthworm", "fish")

BEARER_PANELS = balanced("sporangia_bearers", BEARERS)
OVULE_PANELS = balanced("ovules_and_spores", OVULES)
SPOROPHYLL_PANELS = balanced("sporophyll_parts", SPOROPHYLLS)
OPENING_PANELS = balanced("blastopore_fates", tuple(OPENINGS))
BLOOD_PANELS = balanced("blood_pigments", BLOODS)
