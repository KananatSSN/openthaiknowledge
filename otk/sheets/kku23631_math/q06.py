"""ข้อ 6 — sin θ = 2/3 with θ in [π/2, π]: cos θ = −√5/3 ≈ −0.745 and tan θ = −2/√5 ≈ −0.894. Only cos θ > −3/4 holds (option 3).

The answer is the true option (a tuple if several hold). ``solve`` uses sin² + cos² = 1; ``check`` bisects for θ.
"""

import math
from fractions import Fraction

PARAMS = {"s": Fraction(2, 3)}
ANSWER = 3
VARIANTS = [{"s": Fraction(1, 2)}, {"s": Fraction(4, 5)}, {"s": Fraction(1, 3)}]


def _pick(c, t):
    claims = {1: c <= -0.8, 2: t < -1, 3: c > -0.75, 4: t >= -0.75}
    hits = [k for k, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else tuple(hits)


def solve(s=Fraction(2, 3)):
    c = -math.sqrt(1 - s * s)
    return _pick(c, float(s) / c)


def check(s=Fraction(2, 3)):
    lo, hi = math.pi / 2, math.pi
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.sin(m) > s else (lo, m)
    return _pick(math.cos(lo), math.tan(lo))
