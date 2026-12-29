"""ข้อ 49 — X = [[−1, −1], [1, 2]] with determinant −1.

``check`` multiplies each option by X."""
PARAMS = {'a_first': False}                     # X = A(B + C) when true
ANSWER = '1'
VARIANTS = [{'a_first': True}]
_O = (((-2, -1), (1, 1)), ((2, 1), (-1, -1)), ((1, -1), (-1, 0)), ((-1, 1), (1, 0)))


def _x(a_first):
    A, S = ((0, 1), (1, 2)), ((2 - 1, -1 + 0), (-1 + 1, 3 - 2))
    P, Q = (A, S) if a_first else (S, A)
    return tuple(tuple(sum(P[i][k] * Q[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def solve(a_first=False):
    (a, b), (c, d) = _x(a_first)
    e = a * d - b * c
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == ((d / e, -b / e), (-c / e, a / e)))


def check(a_first=False):
    X = _x(a_first)
    return ', '.join(str(n) for n, o in enumerate(_O, 1)
                     if all(sum(X[i][k] * o[k][j] for k in (0, 1)) == (i == j) for i in (0, 1) for j in (0, 1)))
