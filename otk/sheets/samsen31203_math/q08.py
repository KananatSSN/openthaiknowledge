"""ข้อ 8 — A = 11/12, B = 5/12, C = 13/12: C > A > B, 1/B > 1/A > 1/C and 2A > 3B > C hold, but 2B = 10/12 < A, so statement 4
is false.

The answer is the false statement. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'A': ((1, 2), (1, 3), (3, 4)), 'B': ((3, 2), (3, 4), (1, 3)), 'C': ((1, 4), (3, 2), (2, 3))}
ANSWER = 4
VARIANTS = [{'C': ((1, 4), (2, 2), (1, 6))}, {'B': ((3, 2), (1, 4), (1, 3))}, {'A': ((1, 2), (1, 4), (1, 4))}]
NOTE = 'Variants change one fraction; the answer is then whichever option fails.'


def solve(A=((1, 2), (1, 3), (3, 4)), B=((3, 2), (3, 4), (1, 3)), C=((1, 4), (3, 2), (2, 3))):
    f = lambda t: Fraction(*t)
    A = f(A[0]) - f(A[1]) + f(A[2])
    B = f(B[0]) - (f(B[1]) + f(B[2]))
    C = f(C[0]) + f(C[1]) - f(C[2])
    sts = [C > A > B, 1 / B > 1 / A > 1 / C, 2 * A > 3 * B > C, 2 * B > A > C / 13]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(A=((1, 2), (1, 3), (3, 4)), B=((3, 2), (3, 4), (1, 3)), C=((1, 4), (3, 2), (2, 3))):
    f = lambda t: t[0] / t[1]
    a = f(A[0]) - f(A[1]) + f(A[2])
    b = f(B[0]) - f(B[1]) - f(B[2])
    c = f(C[0]) + f(C[1]) - f(C[2])
    sts = [c > a > b, 1 / b > 1 / a > 1 / c, 2 * a > 3 * b > c, 2 * b > a > c / 13]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
