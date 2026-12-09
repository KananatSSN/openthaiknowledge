"""ข้อ 11 — (x − 1)/(x − 3) < 0 is 1 < x < 3, and √(4x² − 12x + 9) = |2x − 3| ≤ 4 is −1/2 ≤ x ≤ 7/2. The biconditional is true where
both hold or both fail, so ∃x holds on U = [−1, 1/2] (at x < −1/2) and not on the other three: option 4.

The answer is the option (a tuple if several). ``r`` is the bound 4. ``solve`` samples exact rationals; ``check`` samples floats on a
different grid.
"""

from fractions import Fraction

PARAMS = {"r": 4}
ANSWER = 4
VARIANTS = [{"r": 2}, {"r": 6}, {"r": 1}]
# (lo, hi, lo closed, hi closed)
_U = {1: (0, Fraction(1, 2), True, False), 2: (Fraction(-1, 2), 0, True, False), 3: (3, Fraction(7, 2), False, False),
      4: (-1, Fraction(1, 2), True, True)}


def _bi(x, r):
    if x == 3:
        return False
    return ((x - 1) / (x - 3) < 0) == (abs(2 * x - 3) <= r)


def _pick(hits):
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(r=4):
    hits = []
    for o, (lo, hi, lc, hc) in _U.items():
        xs = [lo + (hi - lo) * Fraction(k, 240) for k in range(241)]
        xs = [x for x in xs if (x != lo or lc) and (x != hi or hc)]
        if any(_bi(x, r) for x in xs):
            hits.append(o)
    return _pick(hits)


def check(r=4):
    hits = []
    for o, (lo, hi, lc, hc) in _U.items():
        lo, hi = float(lo), float(hi)
        xs = [lo + (hi - lo) * (k + 0.37) / 997 for k in range(997)]
        if lc:
            xs.append(lo)
        if hc:
            xs.append(hi)
        if any(x != 3 and (((x - 1) / (x - 3) < 0) == (abs(2 * x - 3) <= r + 1e-12)) for x in xs):
            hits.append(o)
    return _pick(hits)
