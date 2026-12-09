"""ข้อ 5 — sin θ = 1/3 with θ in [π/2, π]: cos θ = −2√2/3 ≈ −0.943 and tan θ ≈ −0.354. Only cos θ < −2/3 holds (option 4).

The answer is the true option (a tuple if several). ``solve`` uses sin² + cos² = 1; ``check`` bisects for θ.
"""

import math
from fractions import Fraction

PARAMS = {"s": Fraction(1, 3)}
ANSWER = 4
VARIANTS = [{"s": Fraction(1, 2)}, {"s": Fraction(4, 5)}, {"s": Fraction(1, 10)}]


def _pick(c, t):
    claims = {1: t < -3, 2: c > -1 / 3, 3: t > -1 / 3, 4: c < -2 / 3}
    hits = [k for k, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(s=Fraction(1, 3)):
    c = -math.sqrt(1 - s * s)
    return _pick(c, float(s) / c)


def check(s=Fraction(1, 3)):
    lo, hi = math.pi / 2, math.pi
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.sin(m) > s else (lo, m)
    return _pick(math.cos(lo), math.tan(lo))
