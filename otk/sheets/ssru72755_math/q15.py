"""ข้อ 3 — a ⊕ b = a + b, a ⊙ b = kab (k = 3) on R: a commutative ring, with unity 1/k = 1/3 (a ⊙ (1/3) = a).

A proof item; the answer records the unity. ``check`` tests the ring laws and commutativity at random points and solves a ⊙ u = a by
bisection.
"""

import random

PARAMS = {"k": 3.0}
ANSWER = 1 / 3
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": -2.0}]
TOL = 1e-9
NOTE = "A proof that (R, ⊕, ⊙) is a commutative ring with unity; recorded as the unity."


def solve(k=3.0):
    return 1 / k


def check(k=3.0):
    def dot(a, b):
        return k * a * b

    rng = random.Random(18)
    for _ in range(100):
        a, b, c = (rng.uniform(-3, 3) for _ in range(3))
        if (abs(dot(dot(a, b), c) - dot(a, dot(b, c))) > 1e-9 or abs(dot(a, b + c) - dot(a, b) - dot(a, c)) > 1e-9
                or abs(dot(a, b) - dot(b, a)) > 1e-12):
            return None
    lo, hi = -100.0, 100.0
    a = 1.7
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (dot(a, mid) - a) * (dot(a, lo) - a) > 0 else (lo, mid)
    return (lo + hi) / 2
