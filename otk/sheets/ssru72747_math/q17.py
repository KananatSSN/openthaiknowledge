"""ข้อ 13 — a ∗ b = a + b + kab (k = 2) on R: associative ((1 + k(a ∗ b)) = (1 + ka)(1 + kb)), identity 0, but a = −1/k has no inverse
(a ∗ b = −1/k for every b): a monoid, not a group (for k = 0 it is (R, +), a group).

The answer is the strongest structure. ``check`` tests associativity at random points, finds the identity from a ∗ e = a (linear in e), and tests whether −1/k has an inverse.
"""

import random

PARAMS = {"k": 2.0}
ANSWER = "monoid"
VARIANTS = [{"k": 0.0}, {"k": 1.0}, {"k": -3.0}]


def solve(k=2.0):
    return "group" if k == 0 else "monoid"


def check(k=2.0):
    def op(a, b):
        return a + b + k * a * b

    rng = random.Random(4)
    for _ in range(100):
        a, b, c = (rng.uniform(-3, 3) for _ in range(3))
        if abs(op(op(a, b), c) - op(a, op(b, c))) > 1e-9:
            return "binary operation only"
    # identity: op(0.7, e) − 0.7 is linear in e; one secant step solves it, then it is confirmed on other points
    f0, f1 = op(0.7, 0.0) - 0.7, op(0.7, 1.0) - 0.7
    e = -f0 / (f1 - f0)
    if abs(op(0.7, e) - 0.7) > 1e-9 or abs(op(-2.3, e) + 2.3) > 1e-9 or abs(op(e, 1.9) - 1.9) > 1e-9:
        return "semigroup"
    if k == 0:
        return "group"
    a = -1 / k
    values = {round(op(a, b), 12) for b in (-5.0, 0.0, 1.0, 3.3)}
    return "monoid" if values == {round(a, 12)} and abs(a - e) > 1e-9 else "group"
