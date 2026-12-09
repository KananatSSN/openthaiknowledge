"""ข้อ 6 — เขียน f ด้วย u_c(t): f = 1 (t < 4), eᵗ (4 ≤ t < 8), 0 (t ≥ 8) is f = 1 + (eᵗ − 1)u₄(t) − eᵗu₈(t): each
break adds the jump g_k = f_k − f_{k−1}.

Pieces are written on the basis (1, eᵗ). The answer is ((0, (1, 0)), (4, (−1, 1)), (8, (0, −1))): the shift and g_k's
coefficients. ``solve`` subtracts consecutive pieces; ``check`` samples the piecewise f just after each break, subtracts
the steps found so far and fits the rest on (1, eᵗ) by least squares.
"""

import math

from otk.sheets._shared.calculus import project

PARAMS = {"pieces": ((1.0, 0.0), (0.0, 1.0), (0.0, 0.0)), "breaks": (4.0, 8.0)}
ANSWER = ((0.0, (1.0, 0.0)), (4.0, (-1.0, 1.0)), (8.0, (0.0, -1.0)))
VARIANTS = [{"breaks": (1.0, 2.0)}, {"pieces": ((2.0, 0.0), (1.0, 1.0), (-1.0, 0.0))}, {"pieces": ((0.0, 1.0), (3.0, 0.0), (0.0, 2.0))}]
TOL = 1e-6
BASIS = (lambda t: 1.0, lambda t: math.exp(t))


def solve(pieces, breaks):
    out = [(0.0, tuple(pieces[0]))]
    for k, c in enumerate(breaks, 1):
        out.append((c, tuple(b - a for a, b in zip(pieces[k - 1], pieces[k]))))
    return tuple(out)


def check(pieces, breaks):
    edges = (0.0, *breaks)

    def f(t):
        k = sum(1 for c in breaks if t >= c)
        return sum(w * g(t) for w, g in zip(pieces[k], BASIS))

    found = []
    for k, c in enumerate(edges):
        ts = [c + 0.1 + 0.2 * j for j in range(5)]
        rest = [f(t) - sum(sum(w * g(t) for w, g in zip(coef, BASIS)) for _, coef in found) for t in ts]
        found.append((c, project(ts, rest, BASIS)))
    return tuple(found)
