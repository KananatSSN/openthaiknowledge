"""ข้อ 13 — (a, b) ∗ (c, d) = (c + ad, bd) on R × R* is a group: associative, identity (0, 1), (a, b)⁻¹ = (−a/b, 1/b).

A proof item; the answer records the identity and the inverse of (a, b) = (2, 5). ``check`` tests associativity on random triples
and solves (a, b) ∗ (x, y) = (a, b) and (a, b) ∗ (x, y) = e as linear systems (numpy).
"""

import random

import numpy as np

PARAMS = {"p": (2.0, 5.0)}
ANSWER = ((0.0, 1.0), (-0.4, 0.2))
VARIANTS = [{"p": (1.0, -1.0)}, {"p": (-3.0, 0.5)}, {"p": (0.0, 4.0)}]
TOL = 1e-12
NOTE = "A proof that ∗ makes a group; recorded as the identity and the inverse of (2, 5)."


def op(u, v):
    return (v[0] + u[0] * v[1], u[1] * v[1])


def solve(p=(2.0, 5.0)):
    a, b = p
    return ((0.0, 1.0), (-a / b + 0.0, 1 / b))


def check(p=(2.0, 5.0)):
    rng = random.Random(7)
    for _ in range(50):
        u, v, w = ((rng.uniform(-5, 5), rng.choice([-1, 1]) * rng.uniform(0.2, 5)) for _ in range(3))
        if max(abs(s - t) for s, t in zip(op(op(u, v), w), op(u, op(v, w)))) > 1e-9:
            return None
    a, b = p
    M = np.array([[1.0, a], [0.0, b]])                 # (a, b) ∗ (x, y) = (x + a·y, b·y)
    ident = np.linalg.solve(M, np.array([a, b]))
    inv = np.linalg.solve(M, ident)
    return (tuple(float(t) + 0.0 for t in ident), tuple(float(t) + 0.0 for t in inv))
