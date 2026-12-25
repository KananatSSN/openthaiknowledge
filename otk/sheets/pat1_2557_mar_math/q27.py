"""ข้อ 27 — A⁻¹ + B⁻¹ = A⁻¹(A + B)B⁻¹, so its inverse is B(A + B)⁻¹A and (A + B)⁻¹ = B⁻¹(A⁻¹ + B⁻¹)⁻¹A⁻¹: choice 2.

The stem keeps A and B general; the solver takes two matrices. ``target`` is 'inverse' for (A + B)⁻¹ or 'sum' for A + B. The
answer lists the choices equal to it. ``check`` applies each choice to vectors by Cramer's rule."""
from fractions import Fraction

PARAMS = {'A': ((1, 2), (3, 5)), 'B': ((2, 1), (0, 1)), 'target': 'inverse'}
ANSWER = (2,)
VARIANTS = [{'target': 'sum'}, {'A': ((1, 0), (0, 1)), 'B': ((1, 0), (0, 1))}, {'B': ((4, 1), (2, 3))}]


def solve(A, B, target):
    R = (0, 1)
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in R) for j in R] for i in R]
    add = lambda X, Y: [[X[i][j] + Y[i][j] for j in R] for i in R]

    def inv(X):
        d = Fraction(X[0][0] * X[1][1] - X[0][1] * X[1][0])
        return [[X[1][1] / d, -X[0][1] / d], [-X[1][0] / d, X[0][0] / d]]
    s = add(inv(A), inv(B))
    want = add(A, B) if target == 'sum' else inv(add(A, B))
    rows = (mul(mul(inv(B), s), inv(A)), mul(mul(inv(B), inv(s)), inv(A)), mul(mul(B, s), A), mul(mul(B, inv(s)), A))
    return tuple(i for i, m in enumerate(rows, 1) if m == want)


def check(A, B, target):
    times = lambda X, v: tuple(X[i][0] * v[0] + X[i][1] * v[1] for i in (0, 1))

    def undo(f, v):                                      # the u with f(u) = v
        p, q = f((1, 0)), f((0, 1))
        d = Fraction(p[0] * q[1] - p[1] * q[0])
        return (v[0] * q[1] - v[1] * q[0]) / d, (p[0] * v[1] - p[1] * v[0]) / d
    a, b = (lambda v: times(A, v)), (lambda v: times(B, v))
    a_inv, b_inv = (lambda v: undo(a, v)), (lambda v: undo(b, v))
    mid = lambda v: tuple(x + y for x, y in zip(a_inv(v), b_inv(v)))
    both = lambda v: tuple(x + y for x, y in zip(a(v), b(v)))
    rows = (lambda v: b_inv(mid(a_inv(v))), lambda v: b_inv(undo(mid, a_inv(v))), lambda v: b(mid(a(v))),
            lambda v: b(undo(mid, a(v))))
    good = []
    for i, f in enumerate(rows, 1):
        if all((both(f(v)) == v) if target == 'inverse' else (f(v) == both(v)) for v in ((1, 0), (0, 1), (3, -2))):
            good.append(i)
    return tuple(good)
