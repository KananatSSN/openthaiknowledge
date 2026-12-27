"""Q65: which statements are right? All three (ง): the body usually takes in and makes more
acid than base, vomiting loses acid, and diarrhoea loses base.

The generator marks four blood samples on a graph of pH against hydrogencarbonate and
asks which fits an illness, before the body has made up for it."""

import math

from otk.sets._support.homeostasis_diagrams import BLOOD_POINTS

STATE = {"vomiting": "metabolic_alkalosis", "diarrhoea": "metabolic_acidosis",
         "slow breathing": "respiratory_acidosis", "fast breathing": "respiratory_alkalosis"}
# What the illness itself moves: (quantity, direction).
CAUSE = {"vomiting": ("base", 1), "diarrhoea": ("base", -1), "slow breathing": ("co2", 1),
         "fast breathing": ("co2", -1)}
PARTS = ("respiratory_acidosis", "respiratory_alkalosis", "metabolic_acidosis", "metabolic_alkalosis")


def solve(case="vomiting", parts=PARTS):
    return parts.index(STATE[case]) + 1


def check(case="vomiting", parts=PARTS):
    """Work CO2 out of each plotted point and see which has moved the way the illness does."""
    quantity, way = CAUSE[case]
    found = []
    for mark, part in enumerate(parts, 1):
        ph, base = BLOOD_POINTS[part]
        co2 = base / (0.0301 * 10 ** (ph - 6.1))
        moved = "base" if math.isclose(co2, 40, rel_tol=0.05) else "co2"
        change = base - 24 if moved == "base" else co2 - 40
        if moved == quantity and change * way > 0:
            found.append(mark)
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "vomiting", "parts": PARTS}
VARIANTS = [{"case": c, "parts": (PARTS[2], PARTS[0], PARTS[3], PARTS[1])} for c in STATE if c != "vomiting"]
ANSWER = solve(**PARAMS)
