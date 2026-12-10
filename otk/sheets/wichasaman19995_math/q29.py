"""ข้อ 29 — with u = r⁵: S₅ = 4 and S₁₅ = 4(1 + u + u²) = 7, so u = 1/2 and the sum is S₅/(1 − u) = 8.

The answer is Σaₙ given S₅ = s1 and a₆ + … + a₁₅ = s2. ``check`` recovers r and a₁ and adds the terms."""

import math

PARAMS = {'s1': 4, 's2': 3}
ANSWER = 8
TOL = 1e-9
VARIANTS = [{'s1': 9}, {'s2': -1}, {'s1': 16, 's2': 5}]


def solve(s1=4, s2=3):
    # u² + u + 1 = (s1 + s2)/s1; keep the root with |u| < 1.
    c = 1 - (s1 + s2) / s1
    u = next(x for x in ((-1 + s * math.sqrt(1 - 4 * c)) / 2 for s in (1, -1)) if abs(x) < 1)
    return s1 / (1 - u)


def check(s1=4, s2=3):
    c = 1 - (s1 + s2) / s1
    u = (-1 + math.sqrt(1 - 4 * c)) / 2
    if abs(u) >= 1:
        u = (-1 - math.sqrt(1 - 4 * c)) / 2
    r = math.copysign(abs(u) ** 0.2, u)
    a1 = s1 * (1 - r) / (1 - r ** 5)
    assert math.isclose(sum(a1 * r ** i for i in range(5, 15)), s2, rel_tol=1e-9, abs_tol=1e-12)
    total, term = 0.0, a1
    while abs(term) > 1e-18:
        total += term
        term *= r
    return total
