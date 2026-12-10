"""ข้อ 23 — Ek keeps 9 sweets, not 6; the merchant sells 225, not 375; Somporn pays 11.25 from 20 and gets 8.75 back: only statement 3
holds.

The answer is the true statement (4 if all three hold). Money is in satang. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'sweets': 15, 'give': (2, 5), 'rice': 600, 'sold': (3, 8), 'kg': 150, 'price': 750, 'paid': 2000}
ANSWER = 3
VARIANTS = [{'sweets': 10}, {'sold': (5, 8)}, {'paid': 5000}]


def solve(sweets=15, give=(2, 5), rice=600, sold=(3, 8), kg=150, price=750, paid=2000):
    sts = [sweets - Fraction(sweets * give[0], give[1]) == 6, Fraction(rice * sold[0], sold[1]) == 375,
           paid - Fraction(kg * price, 100) == 875]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    if len(ok) == 3:
        return 4
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(sweets=15, give=(2, 5), rice=600, sold=(3, 8), kg=150, price=750, paid=2000):
    close = lambda a, b: abs(a - b) < 1e-9
    sts = [close(sweets * (1 - give[0] / give[1]), 6), close(rice * sold[0] / sold[1], 375), close(paid / 100 - kg / 100 * price / 100, 8.75)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    if len(ok) == 3:
        return 4
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
