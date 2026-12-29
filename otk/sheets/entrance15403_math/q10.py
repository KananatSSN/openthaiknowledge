"""ข้อ 10 — The radius is 5; C and D are (5, 0) and (0, 5): 10 + 7.5.

``check`` finds the crossing points and uses Heron's formula."""
from math import hypot, sqrt

PARAMS = {'b': (3, 4)}
ANSWER = 17.5
VARIANTS = [{'b': (0, -5)}]


def solve(b=(3, 4)):
    return (5 * abs(b[1]) + 5 * abs(b[0])) / 2


def check(b=(3, 4)):
    r2 = b[0] ** 2 + b[1] ** 2
    d = sqrt(2 * r2 - 25)                       # x + y = 5 and x² + y² = r²: x − y = ±d
    s = 0
    for c in (((5 + d) / 2, (5 - d) / 2), ((5 - d) / 2, (5 + d) / 2)):
        p, q, r = hypot(*b), hypot(*c), hypot(b[0] - c[0], b[1] - c[1])
        h = (p + q + r) / 2
        s += sqrt(h * (h - p) * (h - q) * (h - r))
    return s
