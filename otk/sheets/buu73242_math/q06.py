"""ข้อ 6 — f = h on (−1, 0], −h on (0, 1) (h = 2), 0 for |x| ≥ 1: f is odd, and
(1/√(2π))∫f e^{−iwx}dx = (1/√(2π))·2h i(1 − cos w)/w = 4i(1 − cos w)/(√(2π)w).

The answer is (Re F, Im F) at w = 1, 2, 3. ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"h": 2.0}
WS = (1.0, 2.0, 3.0)
VARIANTS = [{"h": 1.0}, {"h": -3.0}, {"h": 0.5}]
TOL = 1e-10
NOTE = ("The paper does not state the convention and the transcriber left it blank; recorded with (1/√(2π))∫f e^{−iwx}dx "
        "as in Kreyszig, which this course's papers cite (without the factor it is 4i(1 − cos w)/w).")


def solve(h=2.0):
    out = []
    for w in WS:
        out += [0.0, 2 * h * (1 - math.cos(w)) / w / math.sqrt(2 * math.pi)]
    return tuple(out)


def check(h=2.0):
    out = []
    for w in WS:
        re = gauss(lambda x: h * math.cos(w * x), -1.0, 0.0) + gauss(lambda x: -h * math.cos(w * x), 0.0, 1.0)
        im = gauss(lambda x: -h * math.sin(w * x), -1.0, 0.0) + gauss(lambda x: h * math.sin(w * x), 0.0, 1.0)
        out += [re / math.sqrt(2 * math.pi), im / math.sqrt(2 * math.pi)]
    return tuple(out)


ANSWER = solve()
