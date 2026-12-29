"""What the cleavage, four-whys, innate-behaviour, courtship and changing-behaviour plates show.

Drawn by ``otk.pictures.instinct_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

CLEAVAGES = ("bird", "frog", "sea_urchin", "insect")
WHYS = ("brain", "tutor", "offspring", "family_tree")
INNATE = ("egg_rolling", "knee_jerk", "kinesis", "taxis")
SIGNALS = ("firefly", "cicada", "silk_moth", "snails")
CHANGES = ("monkey", "goslings", "birds", "spider")

CLEAVAGE_PANELS = balanced("cleavage_patterns", CLEAVAGES)
WHY_PANELS = balanced("four_whys", WHYS)
INNATE_PANELS = balanced("innate_kinds", INNATE)
SIGNAL_PANELS = balanced("courtship_signals", SIGNALS)
CHANGE_PANELS = balanced("behaviour_changes", CHANGES)
