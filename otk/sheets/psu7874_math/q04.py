"""ข้อ 4 — the base x + 5 must be positive and not 1. For x > −4 the argument must be at least 1: (x + 2)(x − 4)(x + 6) ≥ 0, i.e.
(−4, −2] ∪ [4, ∞); for −5 < x < −4 the argument exceeds 1, which fails. Option 1.

The answer is the matching option. Each option is a union of (lo, hi, lo_closed, hi_closed) with None for ∞. ``solve`` tests the
conditions exactly on a grid of eighths; ``check`` evaluates the logarithm itself on a float grid."""

from fractions import Fraction

PARAMS = {'opts': (((-4, -2, False, True), (4, None, True, False)), ((-5, -2, False, True), (4, None, True, False)), ((-5, -4, False, False), (4, None, True, False)), ((-6, -2, True, True), (4, None, True, False)), ((4, None, True, False),))}
ANSWER = 1
VARIANTS = [{'opts': (((4, None, True, False),), ((-6, -2, True, True), (4, None, True, False)), ((-5, -4, False, False), (4, None, True, False)), ((-5, -2, False, True), (4, None, True, False)), ((-4, -2, False, True), (4, None, True, False)))}, {'opts': (((-5, -2, False, True), (4, None, True, False)), ((-5, -4, False, False), (4, None, True, False)), ((-6, -2, True, True), (4, None, True, False)), ((4, None, True, False),))}, {'opts': (((4, None, True, False),), ((-4, -2, False, True), (4, None, True, False)))}]


def solve(opts=(((-4, -2, False, True), (4, None, True, False)), ((-5, -2, False, True), (4, None, True, False)), ((-5, -4, False, False), (4, None, True, False)), ((-6, -2, True, True), (4, None, True, False)), ((4, None, True, False),))):
    inopt = lambda x, o: any((x > lo or (lc and x == lo)) and (hi is None or x < hi or (hc and x == hi)) for lo, hi, lc, hc in o)
    grid = [Fraction(k, 8) for k in range(-80, 161)]
    sol = set()
    for x in grid:
        base, arg = x + 5, 1 + (x + 2) * (x - 4) * (x + 6)
        if base <= 0 or base == 1 or arg <= 0:
            continue
        if (base > 1 and arg >= 1) or (base < 1 and arg <= 1):
            sol.add(x)
    good = [i + 1 for i, o in enumerate(opts) if all((x in sol) == inopt(x, o) for x in grid)]
    return good[0] if len(good) == 1 else (tuple(good) if good else None)


def check(opts=(((-4, -2, False, True), (4, None, True, False)), ((-5, -2, False, True), (4, None, True, False)), ((-5, -4, False, False), (4, None, True, False)), ((-6, -2, True, True), (4, None, True, False)), ((4, None, True, False),))):
    import math
    inopt = lambda x, o: any((x > lo or (lc and x == lo)) and (hi is None or x < hi or (hc and x == hi)) for lo, hi, lc, hc in o)
    grid = [k / 8 for k in range(-80, 161)]

    def ok(x):
        try:
            return math.log(1 + (x + 2) * (x - 4) * (x + 6)) / math.log(x + 5) >= -1e-12
        except (ValueError, ZeroDivisionError):
            return False

    good = [i + 1 for i, o in enumerate(opts) if all(ok(x) == inopt(x, o) for x in grid)]
    return good[0] if len(good) == 1 else (tuple(good) if good else None)
