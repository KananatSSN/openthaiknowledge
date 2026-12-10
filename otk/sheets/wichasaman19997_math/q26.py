"""ข้อ 26 — a weighted sum of distances w·|cᵢ − x| is least at a weighted median; the weights 1, 2, 2, 2, 2, 1 at
2, 3, 5 − √2, 3 + √2, 5, 6 put it anywhere on [5 − √2, 3 + √2], and at x = 4 the sum is 4 + 4√2.

The answer is the minimum. ``solve`` evaluates at the weighted median; ``check`` takes the least value at
the centres (the function is piecewise linear, so its minimum is at one of them) and confirms with a
fine scan."""

import math

R2 = math.sqrt(2)
PARAMS = {'pts': (2, 3, 5 - R2, 3 + R2, 5, 6), 'wts': (1, 2, 2, 2, 2, 1)}
ANSWER = 4 + 4 * R2
VARIANTS = [{'wts': (1, 1, 1, 1, 1, 1)}, {'wts': (5, 1, 1, 1, 1, 1)}, {'pts': (0, 1, 4, 9, 16, 25)}]


def _value(x, pts, wts):
    return sum(w * abs(c - x) for c, w in zip(pts, wts))


def solve(pts=PARAMS['pts'], wts=PARAMS['wts']):
    half, run = sum(wts) / 2, 0
    for c, w in sorted(zip(pts, wts)):
        run += w
        if run >= half:
            return _value(c, pts, wts)


def check(pts=PARAMS['pts'], wts=PARAMS['wts']):
    best = min(_value(c, pts, wts) for c in pts)
    lo, hi = min(pts), max(pts)
    scan = min(_value(lo + (hi - lo) * i / 20000, pts, wts) for i in range(20001))
    assert scan >= best - 1e-9
    return best
