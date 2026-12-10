"""ข้อ 32 — with side s, A = 4(s − 2) and B = 2s (they do not overlap): 6s − 8 = 82, s = 15, and C is 11 × 13 with perimeter 48.

The answer is C's perimeter. ``check`` tries every side."""

from fractions import Fraction

PARAMS = {'wa': 4, 'wb': 2, 'cut': 82}
ANSWER = 48
VARIANTS = [{'cut': 64}, {'wa': 3}, {'wb': 1, 'cut': 50}]


def solve(wa=4, wb=2, cut=82):
    s = Fraction(cut + wa * wb, wa + wb)
    v = 2 * ((s - wa) + (s - wb))
    return int(v) if v.denominator == 1 else None


def check(wa=4, wb=2, cut=82):
    s = next((s for s in range(1, 1000) if wa * (s - wb) + wb * s == cut), None)
    return None if s is None else 2 * ((s - wa) + (s - wb))
