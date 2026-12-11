"""ข้อ 28 — box plots (min, Q₁, median, Q₃, max), 40 pupils each: ม.4/1 = 15, 40, 55, 70, 80; ม.4/2 = 40, 50, 60, 80, 95.
ก: range 95 − 15 = 80, true. ข: below 40 only in ม.4/1, below its Q₁ = 40: at most 10, true. ค: above 80 only in ม.4/2,
above its Q₃ = 80: at most 10, true. ง: a mean cannot be read off box plots, false. 3 statements.

The answer is how many of the statements follow. ``solve`` uses the quarter rule (at most n/4 below Q₁, …);
``check`` works from quartile positions p(n + 1): k values can lie below a cut only if every summary value
at or above the cut sits at a position beyond k."""

import math
from fractions import Fraction

CLASSES = ((15, 40, 55, 70, 80), (40, 50, 60, 80, 95))
STATEMENTS = (('range', 80), ('below_at_most', (40, 10)), ('above_at_most', (80, 10)), ('mean', Fraction(115, 2)))
PARAMS = {'classes': CLASSES, 'n': 40, 'statements': STATEMENTS}
ANSWER = 3
VARIANTS = [{'statements': (('range', 80), ('below_at_most', (50, 10)), ('above_at_most', (70, 10)))},
            {'statements': (('below_at_most', (55, 20)), ('above_at_most', (55, 20)), ('range', 65))},
            {'classes': ((10, 20, 30, 40, 50), (20, 30, 40, 50, 60)), 'statements': (('range', 50), ('below_at_most', (20, 10)), ('mean', 35))}]


def _below_bound(summary, n, cut):
    shares = (0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1)
    for v, s in zip(summary, shares):
        if cut <= v:
            return s * n
    return n


def solve(classes=CLASSES, n=40, statements=STATEMENTS):
    out = 0
    for kind, v in statements:
        if kind == 'range':
            out += max(c[4] for c in classes) - min(c[0] for c in classes) == v
        elif kind == 'below_at_most':
            out += sum(_below_bound(c, n, v[0]) for c in classes) <= v[1]
        elif kind == 'above_at_most':
            out += sum(_below_bound(tuple(-x for x in reversed(c)), n, -v[0]) for c in classes) <= v[1]
    return out


def _max_below(summary, n, cut):
    # positions of min, Q₁, median, Q₃, max under the (n + 1) rule
    pos = (Fraction(1), Fraction(n + 1, 4), Fraction(n + 1, 2), Fraction(3 * (n + 1), 4), Fraction(n))
    best = 0
    for k in range(n + 1):
        ok = True
        for v, r in zip(summary, pos):
            if v >= cut:
                # both values bracketing position r must not all lie below cut; with v == cut the lower may
                if v == cut and r.denominator != 1:
                    ok &= k <= math.floor(r)
                else:
                    ok &= k < math.ceil(r) or (k < r)
        if ok:
            best = k
    return best


def check(classes=CLASSES, n=40, statements=STATEMENTS):
    out = 0
    for kind, v in statements:
        if kind == 'range':
            out += max(c[4] for c in classes) - min(c[0] for c in classes) == v
        elif kind == 'below_at_most':
            out += sum(_max_below(c, n, v[0]) for c in classes) <= v[1]
        elif kind == 'above_at_most':
            out += sum(_max_below(tuple(-x for x in reversed(c)), n, -v[0]) for c in classes) <= v[1]
        # 'mean' never follows from a box plot
    return out
