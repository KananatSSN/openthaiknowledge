"""ข้อ 12 — ABCD has AB = 10 with right angles at B and D and 45° at A: area 42; EFGH is a right trapezoid 6, 2 with 45° at F, height 4,
area 16: 42 : 16 = 21 : 8.

The answer is the ratio in lowest terms. The shapes are read as the transcript describes them. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'ab': 10, 'dc': 4, 'ef': 6, 'hg': 2}
ANSWER = (21, 8)
VARIANTS = [{'dc': 2}, {'ef': 8}, {'ab': 12, 'hg': 4}]


def solve(ab=10, dc=4, ef=6, hg=2):
    # ABCD: area = triangle ABK (AB²/2 ... ) built from the 45° corner: AB²/4 + ... simplified: AB²/2 − DC²/2 ... via coordinates-free formula
    big = Fraction(ab * ab, 2) - Fraction(dc * dc, 2)
    small = Fraction(ef + hg, 2) * (ef - hg)
    q = big / small
    return (q.numerator, q.denominator)


def check(ab=10, dc=4, ef=6, hg=2):
    import math
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    s = math.sqrt(2)
    t = ab * s - dc
    D = (t / s, t / s)
    C = (D[0] + dc / s, D[1] - dc / s)
    big = shoe([(0, 0), (ab, 0), C, D])
    h = ef - hg
    small = shoe([(0, 0), (ef, 0), (hg, h), (0, h)])
    q = Fraction(big / small).limit_denominator(1000)
    return (q.numerator, q.denominator)
