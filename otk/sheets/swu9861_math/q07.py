"""ข้อ 7 — ABC and ACD share AC, so their areas are as BE : DE = 2 : 5; ABCD = ACD − ABC is 3/5 of ACD: 3 : 5.

The answer is (quadrilateral, triangle) in lowest terms. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'r': (2, 5)}
ANSWER = (3, 5)
VARIANTS = [{'r': (1, 4)}, {'r': (3, 7)}, {'r': (1, 2)}]


def solve(r=(2, 5)):
    v = 1 - Fraction(*r)
    return (v.numerator, v.denominator)


def check(r=(2, 5)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    A, C, D = (0.0, 0.0), (10.0, 0.0), (4.0, 7.0)
    E = (5.0, 0.0)
    t = r[0] / r[1]
    B = (E[0] + t * (D[0] - E[0]), E[1] + t * (D[1] - E[1]))
    q = Fraction(shoe([A, B, C, D]) / shoe([A, C, D])).limit_denominator(1000)
    return (q.numerator, q.denominator)
