"""ข้อ 1.12 — sin A = ED/AE = 1/2 and ADE ~ ABC with ratio AD/AB = 4√3/10, so ADE is 48/100 of ABC: ADE : BCDE = 12 : 13.

The answer is (ADE, BCDE) in lowest terms. ``check`` builds the figure in coordinates."""

from fractions import Fraction

PARAMS = {'ae': 8, 'eb': 2, 'ed': 4}
ANSWER = (12, 13)
VARIANTS = [{'ae': 6, 'eb': 4, 'ed': 3}, {'ed': 6}, {'ae': 10, 'eb': 5, 'ed': 8}]


def solve(ae=8, eb=2, ed=4):
    ab = ae + eb
    ad2 = ae * ae - ed * ed
    r = Fraction(ad2, ab * ab)
    q = r / (1 - r)
    return (q.numerator, q.denominator)


def check(ae=8, eb=2, ed=4):
    import math
    ab = ae + eb
    A = (0.0, 0.0)
    sinA = ed / ae
    cosA = math.sqrt(1 - sinA * sinA)
    B = (ab, 0.0)
    C = (ab, ab * sinA / cosA)
    E = (ae, 0.0)
    D = (ae * cosA * cosA, ae * cosA * sinA)
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    q = Fraction(shoe([A, D, E]) / shoe([B, C, D, E])).limit_denominator(1000)
    return (q.numerator, q.denominator)
