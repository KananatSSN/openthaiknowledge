"""ข้อ 12 — the unpaved 0.6 km is 3/11 of the road, so the road is 2.2 km; a wheel of radius 0.7 m rolls 4.4 m a turn: 500 turns.

The answer is the turns. Lengths are in centimetres. ``check`` rolls the wheel."""

from fractions import Fraction

PARAMS = {'paved': (8, 11), 'unpaved': 60000, 'r': 70}
ANSWER = 500
VARIANTS = [{'r': 35}, {'unpaved': 30000}, {'paved': (5, 8), 'unpaved': 66000}]


def solve(paved=(8, 11), unpaved=60000, r=70):
    road = unpaved / (1 - Fraction(*paved))
    v = road / (2 * Fraction(22, 7) * r)
    return int(v) if v.denominator == 1 else float(v)


def check(paved=(8, 11), unpaved=60000, r=70):
    road = unpaved * paved[1] / (paved[1] - paved[0])
    turns, d = 0, 0.0
    while d < road - 1e-9:
        d += 2 * 22 / 7 * r
        turns += 1
    return turns
