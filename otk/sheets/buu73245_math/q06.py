"""ข้อ 6 — f = e^{ax} (x < 0, a = 3), 2 (0 ≤ x < 1), 0 (x ≥ 1):
F(w) = (1/√(2π))[1/(a − iw) + 2(1 − e^{−iw})/(iw)].

The answer is (Re F, Im F) at w = 1, 2, 3. ``check`` integrates by Gauss quadrature (the left tail cut at x = −40/a).
"""

import cmath
import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 3.0}
WS = (1.0, 2.0, 3.0)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 0.5}]
TOL = 1e-9
NOTE = ("The paper does not state the convention and the transcriber left it blank; recorded with (1/√(2π))∫f e^{−iwx}dx "
        "as in Kreyszig, which this course's papers cite.")


def solve(a=3.0):
    out = []
    for w in WS:
        z = (1 / complex(a, -w) + 2 * (1 - cmath.exp(-1j * w)) / (1j * w)) / math.sqrt(2 * math.pi)
        out += [z.real, z.imag]
    return tuple(out)


def check(a=3.0):
    edges = [-40 / a * (1 - i / 40) for i in range(41)]
    out = []
    for w in WS:
        re = sum(gauss(lambda x: math.exp(a * x) * math.cos(w * x), lo, hi) for lo, hi in zip(edges, edges[1:]))
        im = sum(gauss(lambda x: -math.exp(a * x) * math.sin(w * x), lo, hi) for lo, hi in zip(edges, edges[1:]))
        re += gauss(lambda x: 2 * math.cos(w * x), 0.0, 1.0)
        im += gauss(lambda x: -2 * math.sin(w * x), 0.0, 1.0)
        out += [re / math.sqrt(2 * math.pi), im / math.sqrt(2 * math.pi)]
    return tuple(out)


ANSWER = solve()
