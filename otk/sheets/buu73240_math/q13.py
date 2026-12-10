"""ข้อ 13 — f = x on (−π, −π/2), 0 on (−π/2, π/2), h on (π/2, π) (h = 2), period 2π:
bₙ = (1/π)[∫_{−π}^{−π/2}x sin nx dx + ∫_{π/2}^{π}h sin nx dx]
   = ((π + 2h)cos(nπ/2) − (2π + 2h)(−1)ⁿ)/(2πn) − sin(nπ/2)/(πn²)  (for h = 2 the transcriber's formula).

The answer is b₁, …, b₄. ``solve`` uses the antiderivative −x cos nx/n + sin nx/n²; ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"h": 2.0}
NS = (1, 2, 3, 4)
VARIANTS = [{"h": 0.0}, {"h": 1.0}, {"h": -3.0}]
TOL = 1e-10


def solve(h=2.0):
    out = []
    for n in NS:
        def anti(x):
            return -x * math.cos(n * x) / n + math.sin(n * x) / n ** 2

        part1 = anti(-math.pi / 2) - anti(-math.pi)
        part2 = h * (math.cos(n * math.pi / 2) - math.cos(n * math.pi)) / n
        out.append((part1 + part2) / math.pi)
    return tuple(out)


def check(h=2.0):
    return tuple((gauss(lambda x: x * math.sin(n * x), -math.pi, -math.pi / 2)
                  + gauss(lambda x: h * math.sin(n * x), math.pi / 2, math.pi)) / math.pi for n in NS)


ANSWER = solve()
