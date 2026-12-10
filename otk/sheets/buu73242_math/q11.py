"""ข้อ 11 — H(s) = 6/(s²(s + a)) (a = 3) = L{6t}·L{e^{−at}}: h = ∫₀ᵗ 6τe^{−a(t−τ)}dτ = (6/a)t − 6/a² + (6/a²)e^{−at} = 2t − 2/3 + (2/3)e^{−3t}.

The answer is h at t = 0.5, 1, 2. ``solve`` evaluates the convolution in closed form; ``check`` inverts H by the Talbot contour.
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"a": 3.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 0.5}]
TOL = 1e-8


def solve(a=3.0):
    return tuple(6 / a * t - 6 / a ** 2 + 6 / a ** 2 * math.exp(-a * t) for t in TS)


def check(a=3.0):
    return tuple(talbot(lambda s: 6 / (s * s * (s + a)), t) for t in TS)


ANSWER = solve()
