"""ข้อ 24 — 3x² − 4x + 7 = 11x² − 1 becomes −8x² − 4x + 8 = 0 (option 3); the other options are different equations.

Each option is (lhs, rhs), lowest degree first. The answer is the option with the same solutions as the given equation. ``solve``
compares the moved-over coefficients up to a factor; ``check`` compares roots numerically."""

from fractions import Fraction

PARAMS = {'given': ((7, -4, 3), (-1, 0, 11)), 'options': (((-4, 1, 5), (0, 13)), ((0, -4, 1), (-7, 10, 1)), ((8, -4, -8), (0,)), ((8, -7, 4), (-9, 5, 2)))}
ANSWER = 3
VARIANTS = [{'options': (((8, -4, -8), (0,)), ((-4, 1, 5), (0, 13)), ((0, -4, 1), (-7, 10, 1)), ((8, -7, 4), (-9, 5, 2)))}, {'given': ((7, -4, 3), (-1, 0, 11)), 'options': (((-4, 1, 5), (0, 13)), ((8, -7, 4), (-9, 5, 2)), ((0, -4, 1), (-7, 10, 1)), ((8, -4, -8), (0,)))}, {'options': (((0, -4, 1), (-7, 10, 1)), ((8, -4, -8), (0,)), ((8, -7, 4), (-9, 5, 2)), ((-4, 1, 5), (0, 13)))}]


def solve(given=((7, -4, 3), (-1, 0, 11)), options=(((-4, 1, 5), (0, 13)), ((0, -4, 1), (-7, 10, 1)), ((8, -4, -8), (0,)), ((8, -7, 4), (-9, 5, 2)))):
    def moved(eq):
        lhs, rhs = eq
        return [Fraction((lhs[i] if i < len(lhs) else 0) - (rhs[i] if i < len(rhs) else 0)) for i in range(4)]
    g = moved(given)
    lead = next(c for c in reversed(g) if c)
    g = [c / lead for c in g]
    out = []
    for k, o in enumerate(options, 1):
        m = moved(o)
        if any(m):
            ld = next(c for c in reversed(m) if c)
            if [c / ld for c in m] == g:
                out.append(k)
    assert len(out) == 1
    return out[0]


def check(given=((7, -4, 3), (-1, 0, 11)), options=(((-4, 1, 5), (0, 13)), ((0, -4, 1), (-7, 10, 1)), ((8, -4, -8), (0,)), ((8, -7, 4), (-9, 5, 2)))):
    import numpy as np
    def roots(eq):
        lhs, rhs = eq
        d = [(lhs[i] if i < len(lhs) else 0) - (rhs[i] if i < len(rhs) else 0) for i in range(4)]
        while d and d[-1] == 0:
            d.pop()
        return sorted(np.roots(list(reversed(d))), key=lambda z: (round(z.real, 9), round(z.imag, 9)))
    g = roots(given)
    out = [k for k, o in enumerate(options, 1) if len(roots(o)) == len(g) and all(abs(a - b) < 1e-9 for a, b in zip(roots(o), g))]
    return out[0] if len(out) == 1 else None
