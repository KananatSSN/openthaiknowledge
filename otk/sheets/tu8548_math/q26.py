"""ข้อ 26 — 8(A + 6) = 7(B + 6) and 13(A − 3) = 11(B − 3) give A = 36 and B = 42; in five years they total 88.

The answer is the total. ``check`` tries ages."""

from fractions import Fraction

PARAMS = {'r1': (7, 8), 'r2': (11, 13), 'fwd': 6, 'back': 3, 'later': 5}
ANSWER = 88
VARIANTS = [{'later': 10}, {'fwd': 10, 'r1': (23, 26)}, {'back': 6, 'r2': (5, 6)}]


def solve(r1=(7, 8), r2=(11, 13), fwd=6, back=3, later=5):
    (p, q), (s, t) = r1, r2
    # q(A + fwd) = p(B + fwd) ; t(A - back) = s(B - back)
    M = [[Fraction(q), Fraction(-p), Fraction(p * fwd - q * fwd)], [Fraction(t), Fraction(-s), Fraction(t * back - s * back)]]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = (M[0][2] * M[1][1] - M[0][1] * M[1][2]) / det
    B = (M[0][0] * M[1][2] - M[0][2] * M[1][0]) / det
    v = A + B + 2 * later
    return int(v) if v.denominator == 1 else float(v)


def check(r1=(7, 8), r2=(11, 13), fwd=6, back=3, later=5):
    (p, q), (s, t) = r1, r2
    for A in range(back + 1, 400):
        for B in range(back + 1, 400):
            if q * (A + fwd) == p * (B + fwd) and t * (A - back) == s * (B - back):
                return A + B + 2 * later
    return None
