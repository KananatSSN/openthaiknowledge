"""ข้อ 23 — 5|x + y + 4| = |7x − y + 4| gives two lines through the centres; with 4x + 3y = 2: (2, −2), r² = 8 and (−4, 6), r² = 18.

``c`` is the 2. The answer lists (h, k, r²) from the smallest h. ``check`` moves along the line and uses bisection."""
import math
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = ((-4, 6, 18), (2, -2, 8))
VARIANTS = [{'c': 7}, {'c': -1}, {'c': 12}]


def solve(c):
    out = []
    for s in (1, -1):
        # 7x − y + 4 = 5s(x + y + 4) and 4x + 3y = c
        a, b, d = 7 - 5 * s, -1 - 5 * s, 20 * s - 4
        det = 3 * a - 4 * b
        x, y = Fraction(3 * d - b * c, det), Fraction(a * c - 4 * d, det)
        out.append((x, y, (x + y + 4) ** 2 / 2))
    return tuple(sorted(out))


def check(c):
    at = lambda t: (c / 4 + 3 * t, -4 * t)
    one = lambda x, y: abs(x + y + 4) / math.sqrt(2)
    g = lambda t: one(*at(t)) - abs(7 * at(t)[0] - at(t)[1] + 4) / math.sqrt(50)
    ts = [-20.00371 + k / 100 for k in range(4001)]
    out = []
    for p, q in zip(ts, ts[1:]):
        if g(p) * g(q) < 0:
            for _ in range(80):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            out.append((*at(p), one(*at(p)) ** 2))
    return tuple(sorted(out))
