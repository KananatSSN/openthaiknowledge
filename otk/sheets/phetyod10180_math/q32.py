"""ข้อ 32 — AB = 2p + q and AC = 5p + (m − 1)q are parallel when m − 1 = 5/2, so m = 7/2.

The printed key gives −13/2, which belongs to OB = 3p − 2q (the variant). ``check`` tests m in quarters."""
from fractions import Fraction

PARAMS = {'s': 2}
ANSWER = 3.5
VARIANTS = [{'s': -2}]


def solve(s=2):
    return float(1 + Fraction(5, 2) * (s - 1))


def check(s=2):
    hits = [k / 4 for k in range(-200, 201) if 1 * (4 * s - k) + 3 * (k - 4) + 6 * (4 - 4 * s) == 0]
    assert len(hits) == 1
    return hits[0]
