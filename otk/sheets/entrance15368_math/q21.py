"""ข้อ 21 — 76 = 5 · 4 + 100 − S + 16, so S = 60.

``check`` builds data with these sums."""
from fractions import Fraction as F

PARAMS = {'sx': -8, 'sy': 4, 'total': 76}
ANSWER = 60
VARIANTS = [{'sy': 6}, {'total': 100}]


def solve(sx=-8, sy=4, total=76):
    return 5 * sy + 100 - 2 * sx - total


def check(sx=-8, sy=4, total=76):
    # eight equal pairs and two that differ by ±1 in x and ±t in y; t sets the total
    mx, my = F(sx, 10), F(sy, 10)

    def data(t):
        return [(mx, my)] * 8 + [(mx + 1, my + t), (mx - 1, my - t)]

    def value(t):
        return sum((5 - x) * (y + 2) for x, y in data(t))
    t = (total - value(0)) / (value(1) - value(0))
    assert value(t) == total
    return sum(x * y for x, y in data(t))
