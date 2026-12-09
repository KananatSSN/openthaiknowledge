"""ข้อ 6 — f = e^{−ax}, x ≥ 0 (a = 2), 0 otherwise: F(w) = (1/√(2π))∫₀^∞ e^{−ax}e^{−iwx}dx = 1/(√(2π)(a + iw)).

The answer is (Re F, Im F) at w = 0, 1, 3. ``check`` integrates the real and imaginary parts by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0}
WS = (0.0, 1.0, 3.0)
VARIANTS = [{"a": 1.0}, {"a": 0.5}, {"a": 4.0}]
TOL = 1e-9
NOTE = "The paper does not state the convention; recorded with (1/√(2π))∫f e^{−iwx}dx, as in Kreyszig, which the paper cites."


def solve(a=2.0):
    out = []
    for w in WS:
        z = 1 / (math.sqrt(2 * math.pi) * complex(a, w))
        out += [z.real, z.imag]
    return tuple(out)


def check(a=2.0):
    out = []
    edges = [i * 2 / a for i in range(41)]
    for w in WS:
        re = sum(gauss(lambda x: math.exp(-a * x) * math.cos(w * x), lo, hi) for lo, hi in zip(edges, edges[1:]))
        im = sum(gauss(lambda x: -math.exp(-a * x) * math.sin(w * x), lo, hi) for lo, hi in zip(edges, edges[1:]))
        out += [re / math.sqrt(2 * math.pi), im / math.sqrt(2 * math.pi)]
    return tuple(out)


ANSWER = solve()
