"""ข้อ 8 — 24 values; P₇₀ sits at position 0.7 · 25 = 17.5, halfway between the 17th value 60 + x and the 18th, 70.
So (60 + x + 70)/2 = 69 and x = 8. (The key uses this (N + 1) rule, as the printed solution shows.)

The answer is the digit x. ``solve`` solves the halfway equation; ``check`` tries every digit, sorts the
data and interpolates the percentile."""

from fractions import Fraction

PLOT = ((4, (2, 4, 5, 6)), (5, (1, 1, 2, 3, 5, 8)), (6, (0, 0, 0, 2, 3, 4, None)), (7, (0, 1, 1, 2)), (8, (1, 2, 3)))
PARAMS = {'plot': PLOT, 'p': 70, 'value': 69}
ANSWER = 8
VARIANTS = [{'value': Fraction(137, 2)}, {'value': Fraction(135, 2)}, {'p': 68, 'value': 66}]


def _data(plot, x):
    return sorted(10 * s + (x if leaf is None else leaf) for s, leaves in plot for leaf in leaves)


def solve(plot=PLOT, p=70, value=69):
    n = sum(len(leaves) for _, leaves in plot)
    pos = Fraction(p * (n + 1), 100)
    k, frac = int(pos), pos - int(pos)
    # The unknown sits at position k (the last 6-stem value, before the 7s) for x ≥ 4.
    base = _data(plot, 9)
    stem = next(s for s, leaves in plot if None in leaves)
    upper = base[k]                                   # the value at position k + 1
    x = (value - upper * frac) / (1 - frac) - 10 * stem
    return int(x) if x.denominator == 1 and 0 <= x <= 9 and _data(plot, int(x))[k - 1] == 10 * stem + x else None


def check(plot=PLOT, p=70, value=69):
    hits = []
    for x in range(10):
        data = _data(plot, x)
        pos = Fraction(p * (len(data) + 1), 100)
        k, frac = int(pos), pos - int(pos)
        if data[k - 1] + frac * (data[k] - data[k - 1]) == value:
            hits.append(x)
    return hits[0] if len(hits) == 1 else None
