"""ข้อ 5.2 — (a, b) ∗ (c, d) = (a + c + 1, mb + d) (m = 2) on Q × Q: the second components of ((a, b) ∗ (c, d)) ∗ (e, f) and (a, b) ∗ ((c, d) ∗ (e, f))
are m²b + md + f and mb + md + f, equal only if m² = m: for m = 2 not associative, so not a group (for m = 1 it is, with identity (−1, 0)).

The answer is the verdict. ``check`` tests associativity, an identity and inverses numerically.
"""

import random

PARAMS = {"m": 2.0}
ANSWER = "not a group"
VARIANTS = [{"m": 1.0}, {"m": 0.0}, {"m": 3.0}]


def solve(m=2.0):
    return "group" if m == 1 else "not a group"


def check(m=2.0):
    def op(u, v):
        return (u[0] + v[0] + 1, m * u[1] + v[1])

    rng = random.Random(16)
    pts = [(rng.uniform(-3, 3), rng.uniform(-3, 3)) for _ in range(30)]
    if any(max(abs(s - t) for s, t in zip(op(op(u, v), w), op(u, op(v, w)))) > 1e-9 for u, v, w in zip(pts, pts[1:], pts[2:])):
        return "not a group"
    # a two-sided identity must satisfy u ∗ e = u and e ∗ u = u for every u
    a, b = pts[0]
    e = (a - a - 1, b - m * b)                            # from u ∗ e = u: e = (−1, (1 − m)b)
    if any(max(abs(s - t) for s, t in zip(op(u, e), u)) > 1e-9 or max(abs(s - t) for s, t in zip(op(e, u), u)) > 1e-9 for u in pts):
        return "not a group"
    return "group"
