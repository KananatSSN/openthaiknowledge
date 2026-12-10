"""ข้อ 23 — (a, b) ∗ (c, d) = (c + pad, qbd) on R × R* ((p, q) = (2, 3)): the first components of ((a, b) ∗ (c, d)) ∗ (x, y) and
(a, b) ∗ ((c, d) ∗ (x, y)) are x + pcy + p²ady and x + pcy + pqady, equal only if p² = pq: with p ≠ q, ∗ is not associative — not a
semigroup, so neither monoid nor group ((1, 2) ∗ ((0, 1) ∗ (1, 1)) = (7, 18) ≠ (5, 18)).

The answer is the strongest structure ("none" when not associative). ``solve`` uses the conditions (p = q ≠ 0: a group with identity
(0, 1/q); p = 0: a semigroup without identity); ``check`` tests associativity, an identity and inverses numerically.
"""

import random

import numpy as np

PARAMS = {"p": 2.0, "q": 3.0}
ANSWER = "none"
VARIANTS = [{"p": 1.0, "q": 1.0}, {"p": 0.0, "q": 3.0}, {"p": 3.0, "q": 3.0}]


def solve(p=2.0, q=3.0):
    if p * p != p * q:
        return "none"
    return "semigroup" if p == 0 else "group"


def check(p=2.0, q=3.0):
    def op(u, v):
        return (v[0] + p * u[0] * v[1], q * u[1] * v[1])

    rng = random.Random(11)
    pts = [(rng.uniform(-3, 3), rng.choice([-1, 1]) * rng.uniform(0.3, 3)) for _ in range(30)]
    if any(max(abs(s - t) for s, t in zip(op(op(u, v), w), op(u, op(v, w)))) > 1e-9 for u, v, w in zip(pts, pts[1:], pts[2:])):
        return "none"
    # identity: (a, b) ∗ (x, y) = (a, b) is linear in (x, y): x + pa·y = a, qb·y = b
    a, b = pts[0]
    M = np.array([[1.0, p * a], [0.0, q * b]])
    if abs(np.linalg.det(M)) < 1e-12:
        return "semigroup"
    e = tuple(np.linalg.solve(M, np.array([a, b])))
    if any(max(abs(s - t) for s, t in zip(op(u, e), u)) > 1e-9 or max(abs(s - t) for s, t in zip(op(e, u), u)) > 1e-9 for u in pts):
        return "semigroup"
    for u in pts:
        N = np.array([[1.0, p * u[0]], [0.0, q * u[1]]])
        v = tuple(np.linalg.solve(N, np.array(e)))
        if v[1] == 0 or max(abs(s - t) for s, t in zip(op(v, u), e)) > 1e-9:
            return "monoid"
    return "group"
