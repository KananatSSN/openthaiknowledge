"""ข้อ 4 — a ∗ b = kab (k = 1/2) on R*: associative and commutative, identity 1/k = 2, a⁻¹ = 1/(k²a) = 4/a: an abelian group.

A proof item; the answer records (the identity, the inverse of 1). ``check`` tests associativity and commutativity at random points and
solves a ∗ e = a and a ∗ b = e by bisection.
"""

import random

PARAMS = {"k": 0.5}
ANSWER = (2.0, 4.0)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.25}]
TOL = 1e-9
NOTE = "A proof that (R*, ∗) is an abelian group; recorded as the identity and the inverse of 1."


def solve(k=0.5):
    return (1 / k, 1 / (k * k))


def check(k=0.5):
    def op(a, b):
        return k * a * b

    rng = random.Random(15)
    for _ in range(100):
        a, b, c = (rng.choice([-1, 1]) * rng.uniform(0.1, 5) for _ in range(3))
        if abs(op(op(a, b), c) - op(a, op(b, c))) > 1e-9 or abs(op(a, b) - op(b, a)) > 1e-12:
            return None

    def root(f, lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (f(mid) > 0) == (f(lo) > 0) else (lo, mid)
        return (lo + hi) / 2

    e = root(lambda x: op(1.5, x) - 1.5, 1e-6, 1e3)
    inv = root(lambda x: op(1.0, x) - e, 1e-6, 1e3)
    return (e, inv)
