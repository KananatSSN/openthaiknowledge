"""ข้อ 1.26 — (0, 2) and (−1, 2) are 1 apart; a² = 4 and b = −6 give (a + b)² = 16 or 64; A(6, −2) and B(6, 2) lie on x = 6, parallel
to the y-axis: one statement is true (option 1).

The answer is the number of true statements. ``check`` solves the pair equation by search."""

from fractions import Fraction

PARAMS = {'p': ((0, 2), (-1, 2)), 'e': (1, 3, -2, 3), 'AB': ((6, -2), (6, 2))}
ANSWER = 1
VARIANTS = [{'p': ((0, 2), (-2, 2))}, {'AB': ((6, -2), (5, 2))}, {'e': (1, 3, -2, 1)}]


def solve(p=((0, 2), (-1, 2)), e=(1, 3, -2, 3), AB=((6, -2), (6, 2))):
    import math
    s1 = math.dist(*p) == 2
    a2 = e[1] + e[0]
    b = e[2] * e[3]
    a = math.isqrt(a2)
    vals = {(a + b) ** 2, (-a + b) ** 2} if a * a == a2 else set()
    s2 = vals == {16}
    s3 = AB[0][0] == AB[1][0]
    sts = [s1, s2, s3]
    return sum(sts)


def check(p=((0, 2), (-1, 2)), e=(1, 3, -2, 3), AB=((6, -2), (6, 2))):
    import math
    s1 = abs(math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) - 2) < 1e-12
    vals = {(a + b) ** 2 for a in range(-20, 21) for b in range(-60, 61) if a * a - e[0] == e[1] and Fraction(b, e[3]) == e[2]}
    s2 = vals == {16}
    s3 = AB[0][0] == AB[1][0] and AB[0][1] != AB[1][1]
    sts = [s1, s2, s3]
    return sum(sts)
