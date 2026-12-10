"""ข้อ 22 — G = (−c, c) (c = 2) with a ∗ b = (c²a + c²b)/(ab + c²) = (a + b)/(1 + ab/c²) is an abelian group: with a = c·tanh u, a ∗ b =
c·tanh(u + v), so ∗ is closed, associative and commutative, with identity 0 and a⁻¹ = −a.

A proof item; the answer records (the identity, the inverse of a = 1). ``check`` tests closure, associativity and commutativity at
random points, solves a ∗ e = a by a secant step and a ∗ b = e for b by bisection.
"""

import random

PARAMS = {"c": 2.0}
ANSWER = (0.0, -1.0)
VARIANTS = [{"c": 1.5}, {"c": 3.0}, {"c": 10.0}]
TOL = 1e-9
NOTE = "A proof that (G, ∗) is an abelian group; recorded as the identity and the inverse of 1."


def solve(c=2.0):
    return (0.0, -1.0)


def check(c=2.0):
    def op(a, b):
        return (c * c * a + c * c * b) / (a * b + c * c)

    rng = random.Random(10)
    for _ in range(200):
        a, b, d = (rng.uniform(-c, c) * 0.999 for _ in range(3))
        ab = op(a, b)
        if not -c < ab < c or abs(op(ab, d) - op(a, op(b, d))) > 1e-9 or abs(ab - op(b, a)) > 1e-12:
            return None
    a = 0.7 * c
    f0, f1 = op(a, 0.0) - a, op(a, 0.1 * c) - a
    e = -f0 * 0.1 * c / (f1 - f0)
    lo, hi = -c * 0.999999, c * 0.999999
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if op(1.0, mid) < e else (lo, mid)
    return (round(e, 12) + 0.0, (lo + hi) / 2)
