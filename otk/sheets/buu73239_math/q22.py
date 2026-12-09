"""ข้อ 22 — H(s) = 6(s − 2)/(s⁴(s² − 4s + 13)) = (6/s⁴)·(s − 2)/((s − 2)² + 9), so h = t³ * e^{2t}cos 3t =
∫₀ᵗ(t − τ)³e^{2τ}cos 3τ dτ.

The paper asks for the convolution integral only; the answer records its value at t = 0.5, 1, 1.5. ``solve`` integrates the
convolution by Gauss quadrature; ``check`` inverts H by the Talbot contour (shifted past the poles at 2 ± 3i).
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"w": 3.0}
TS = (0.5, 1.0, 1.5)
VARIANTS = [{"w": 1.0}, {"w": 2.0}, {"w": 0.5}]
TOL = 1e-7
NOTE = "The paper asks for the convolution integral only; the recorded answer is its value at t = 0.5, 1, 1.5."


def solve(w=3.0):
    return tuple(gauss(lambda u: (t - u) ** 3 * math.exp(2 * u) * math.cos(w * u), 0.0, t) for t in TS)


def check(w=3.0):
    def big_h(s):
        return 6 * (s - 2) / (s ** 4 * ((s - 2) ** 2 + w * w))

    return tuple(talbot(big_h, t, sigma=3.0) for t in TS)


ANSWER = solve()
