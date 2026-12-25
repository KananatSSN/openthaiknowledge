"""Q48: which animal, stimulus and receptor go together? A monkey, a high sound and the
start of the cochlea (ก). A planarian senses light with eyespots, a grasshopper's
eardrum is on its abdomen, and human receptors for light touch lie mostly in the dermis.

The generator asks where along the cochlea one of four tones is felt."""

import math

from otk.sets._support.nerve_diagrams import SPOT_PLACES

TONES = (200, 1000, 4000, 12000)
FROM_BASE = ("base", "lower", "upper", "apex")


def solve(tone=12000, parts=("base", "lower", "upper", "apex")):
    """The highest tone is felt nearest the base."""
    return parts.index(FROM_BASE[sorted(TONES, reverse=True).index(tone)]) + 1


def check(tone=12000, parts=("base", "lower", "upper", "apex")):
    """Greenwood's map of the human cochlea: f = 165.4 (10^(2.1 x) - 0.88), x from the tip."""
    from_base = 1 - math.log10(tone / 165.4 + 0.88) / 2.1
    nearest = min(SPOT_PLACES, key=lambda spot: abs(SPOT_PLACES[spot] - from_base))
    return parts.index(nearest) + 1


PARAMS = {"tone": 12000, "parts": ("base", "lower", "upper", "apex")}
VARIANTS = [{"tone": t, "parts": ("upper", "base", "apex", "lower")} for t in TONES[:3]]
ANSWER = solve(**PARAMS)
