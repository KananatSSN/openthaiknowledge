"""ข้อ 15 — x = sec θ เปลี่ยน ∫₁² เป็น ∫_a^b: a = arcsec 1 = 0, b = arcsec 2 = π/3, b − a = π/3 ∈ [π/4, π/2].

The answer is (b − a, the option whose interval holds it) = (π/3, 4); options k = 1…5 are the intervals
[(k − 3)π/4, (k − 2)π/4]. ``check`` bisects sec θ = x on [0, π/2).
"""

import math

PARAMS = {"lo": 1.0, "hi": 2.0}
ANSWER = (math.pi / 3, 4)
VARIANTS = [{"hi": math.sqrt(2)}, {"lo": math.sqrt(2), "hi": 2.0}, {"hi": 10.0}]
TOL = 1e-9
NOTE = "The key leaves this item blank; b − a = π/3 lies in [π/4, π/2] (option 4)."


def _option(width):
    return min(k for k in range(1, 6) if width <= (k - 2) * math.pi / 4 + 1e-12)


def solve(lo=1.0, hi=2.0):
    width = math.acos(1 / hi) - math.acos(1 / lo)
    return (width, _option(width))


def check(lo=1.0, hi=2.0):
    def arcsec(x):
        a, b = 0.0, math.pi / 2 - 1e-15
        for _ in range(200):
            mid = (a + b) / 2
            a, b = (mid, b) if 1 / math.cos(mid) < x else (a, mid)
        return (a + b) / 2

    width = arcsec(hi) - arcsec(lo)
    return (width, _option(width))
