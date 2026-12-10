"""ข้อ 8 — A = 11/12, B = 5/12, C = 7/12: 2A = 22/12 > 3B = 15/12 > 2C = 14/12 holds (option 3); the others fail.

The answer is the true option. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'A': ((1, 2), (1, 3), (3, 4)), 'B': ((3, 2), (3, 4), (1, 3)), 'C': ((1, 4), (2, 2), (2, 3))}
ANSWER = 3
VARIANTS = [{'C': ((1, 4), (2, 2), (1, 6))}, {'B': ((3, 2), (1, 4), (1, 3))}, {'A': ((1, 2), (1, 4), (3, 4))}]
NOTE = 'Variants change one fraction; the answer is then whichever option holds.'


def solve(A=((1, 2), (1, 3), (3, 4)), B=((3, 2), (3, 4), (1, 3)), C=((1, 4), (2, 2), (2, 3))):
    f = lambda t: Fraction(*t)
    A = f(A[0]) - f(A[1]) + f(A[2])
    B = f(B[0]) - (f(B[1]) + f(B[2]))
    C = f(C[0]) + f(C[1]) - f(C[2])
    sts = [C > B > A, 1 / B > 1 / A > 1 / C, 2 * A > 3 * B > 2 * C, 2 * B > A > C / 7]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(A=((1, 2), (1, 3), (3, 4)), B=((3, 2), (3, 4), (1, 3)), C=((1, 4), (2, 2), (2, 3))):
    f = lambda t: t[0] / t[1]
    a = f(A[0]) - f(A[1]) + f(A[2])
    b = f(B[0]) - f(B[1]) - f(B[2])
    c = f(C[0]) + f(C[1]) - f(C[2])
    sts = [c > b > a, 1 / b > 1 / a > 1 / c, 2 * a > 3 * b > 2 * c, 2 * b > a > c / 7]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else tuple(ok)
