"""First-order equations M dx + N dy = 0 as term lists, with closed and numeric classifiers.

A term is (coef, i, j, kind): coef·xⁱ·yʲ times 1 ("poly"), e^{y/x} ("exp_ratio"), or a
function of x alone: eˣ ("exp_x"), sin x ("sin_x"), cos x ("cos_x"), sin²x ("sin2_x"),
csc x ("csc_x"). ``classify`` decides homogeneous / linear / exact / separable from the terms
(degrees, y-dependence, symbolic M_y − N_x); ``classify_numeric`` decides the same from
values only, by finite differences and scaling tests. Solvers use the first, checks the second.
"""

from __future__ import annotations

import math
from collections import defaultdict

_FACTOR = {"poly": lambda x, y: 1.0, "exp_ratio": lambda x, y: math.exp(y / x), "exp_x": lambda x, y: math.exp(x),
           "sin_x": lambda x, y: math.sin(x), "cos_x": lambda x, y: math.cos(x), "sin2_x": lambda x, y: math.sin(x) ** 2,
           "sincos_x": lambda x, y: math.sin(x) * math.cos(x), "csc_x": lambda x, y: 1 / math.sin(x),
           "csccot_x": lambda x, y: math.cos(x) / math.sin(x) ** 2}
X_ONLY = {"exp_x", "sin_x", "cos_x", "sin2_x", "sincos_x", "csc_x", "csccot_x"}


def value(terms, x, y):
    return sum(c * x ** i * y ** j * _FACTOR[k](x, y) for c, i, j, k in terms)


def _collect(terms):
    out = defaultdict(float)
    for c, i, j, k in terms:
        if c:
            out[(i, j, k)] += c
    return {key: c for key, c in out.items() if abs(c) > 1e-15}


def d_dy(terms):
    out = []
    for c, i, j, k in terms:
        if j:
            out.append((c * j, i, j - 1, k))
        if k == "exp_ratio":
            out.append((c, i - 1, j, k))
    return _collect(out)


def d_dx(terms):
    out = []
    for c, i, j, k in terms:
        if i:
            out.append((c * i, i - 1, j, k))
        if k == "exp_x":
            out.append((c, i, j, k))
        if k == "sin_x":
            out.append((c, i, j, "cos_x"))
        if k == "cos_x":
            out.append((-c, i, j, "sin_x"))
        if k == "sin2_x":
            out.append((2 * c, i, j, "sincos_x"))
        if k == "csc_x":
            out.append((-c, i, j, "csccot_x"))
        if k in ("sincos_x", "csccot_x"):
            raise NotImplementedError(f"d/dx of {k} terms")
        if k == "exp_ratio":
            out.append((-c, i - 2, j + 1, k))
    return _collect(out)


def _rank_one(terms):
    """True when the terms factor as f(x)·g(y): rows are x-factors (power, kind), columns y-powers."""
    cells = {((i, k), j): c for (i, j, k), c in _collect(terms).items()}
    rows = sorted({r for r, _ in cells})
    cols = sorted({j for _, j in cells})
    grid = [[cells.get((r, j), 0.0) for j in cols] for r in rows]
    # rank one: every 2x2 minor vanishes
    return all(abs(grid[a][c] * grid[b][d] - grid[a][d] * grid[b][c]) < 1e-12
               for a in range(len(rows)) for b in range(a + 1, len(rows))
               for c in range(len(cols)) for d in range(c + 1, len(cols)))


def classify(m, n):
    """Set of types of M dx + N dy = 0 among homogeneous, linear, exact, separable."""
    m = [t for t in m if t[0]]
    n = [t for t in n if t[0]]
    found = set()
    degrees = {i + j for _, i, j, k in m + n}
    if all(k not in X_ONLY for *_, k in m + n) and len(degrees) == 1:
        found.add("homogeneous")
    if all(j == 0 and k != "exp_ratio" for _, i, j, k in n) and all(j <= 1 and k != "exp_ratio" for _, i, j, k in m):
        found.add("linear")
    if d_dy(m) == d_dx(n):
        found.add("exact")
    # separable: M = f(x)·g(y) and N = h(x)·k(y); a polynomial factors that way exactly
    # when its coefficient matrix [c_ij] has rank one.
    if all(k != "exp_ratio" for *_, k in m + n) and _rank_one(m) and _rank_one(n):
        found.add("separable")
    return tuple(sorted(found))


def classify_numeric(m, n):
    """The same classification from sampled values only."""
    def f(x, y):
        return -value(m, x, y) / value(n, x, y)

    pts = [(1.3, 0.4), (1.7, -0.6), (2.2, 0.9), (1.1, 1.3)]
    h = 1e-4
    found = set()
    if all(abs(f(2.5 * x, 2.5 * y) - f(x, y)) < 1e-9 * max(1, abs(f(x, y))) for x, y in pts):
        found.add("homogeneous")
    if all(abs(f(x, y + 0.2) - 2 * f(x, y) + f(x, y - 0.2)) < 1e-8 * max(1, abs(f(x, y))) for x, y in pts):
        found.add("linear")
    my = [(value(m, x, y + h) - value(m, x, y - h)) / (2 * h) for x, y in pts]
    nx = [(value(n, x + h, y) - value(n, x - h, y)) / (2 * h) for x, y in pts]
    if all(abs(a - b) < 1e-6 * max(1, abs(a)) for a, b in zip(my, nx)):
        found.add("exact")
    (x1, y1), (x2, y2) = pts[0], pts[2]
    if abs(f(x1, y1) * f(x2, y2) - f(x1, y2) * f(x2, y1)) < 1e-9 and all(
            abs(f(x, y)) > 0 for x, y in pts):
        found.add("separable")
    return tuple(sorted(found))
