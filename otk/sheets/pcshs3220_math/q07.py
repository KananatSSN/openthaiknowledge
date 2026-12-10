"""ข้อ 7 — the diagonal halves the square and each later cut halves the triangle again; after 6 cuts the shaded triangle is 1/64:
the square is 64 times it.

The answer is the ratio. ``cuts`` is the number of halvings read from the figure. ``check`` cuts right triangles in coordinates."""

from fractions import Fraction

PARAMS = {'cuts': 6}
ANSWER = 64
VARIANTS = [{'cuts': 4}, {'cuts': 8}, {'cuts': 5}]
NOTE = 'The number of cuts (6) is read from the figure.'


def solve(cuts=6):
    return 2 ** cuts


def check(cuts=6):
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    B, C, D = (Fraction(1), Fraction(1)), (Fraction(1), Fraction(0)), (Fraction(0), Fraction(0))
    tri = (B, C, D)                                    # right angle at C
    for _ in range(cuts - 1):
        P, Q, R = tri                                  # right angle at Q; drop from Q to the hypotenuse's midpoint
        M = ((P[0] + R[0]) / 2, (P[1] + R[1]) / 2)
        tri = (Q, M, R)                                # isosceles right triangle, right angle at M
    v = 1 / area(*tri)
    return int(v) if v.denominator == 1 else float(v)
