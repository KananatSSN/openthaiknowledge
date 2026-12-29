"""ข้อ 39 — P₈₅ is at place 0.85 · 50 = 42.5, between 83 and 84, so the lowest score above it is 84.

``check`` uses the statistics module."""
import statistics
from fractions import Fraction

PLOT = {3: '4558', 4: '056788', 5: '0123456677', 6: '2225558899', 7: '05556889', 8: '0233457', 9: '0345'}
SCORES = tuple(10 * stem + int(leaf) for stem, leaves in PLOT.items() for leaf in leaves)
PARAMS = {'percent': 85}
ANSWER = 84
VARIANTS = [{'percent': 50}, {'percent': 90}, {'percent': 25}]


def solve(percent=85):
    assert len(SCORES) == 49
    whole, part = divmod(Fraction(percent * 50, 100), 1)
    cut = SCORES[whole - 1] + part * (SCORES[whole] - SCORES[whole - 1])
    return next(s for s in SCORES if s > cut)


def check(percent=85):
    cut = statistics.quantiles(SCORES, n=100)[percent - 1]
    return min(s for s in SCORES if s > cut + 1e-9)
