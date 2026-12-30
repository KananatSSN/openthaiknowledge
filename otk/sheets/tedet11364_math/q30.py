"""ข้อ 30 — 66 at both ends and 36 for each of the 13 others.

``check`` adds the half squares of 1 cm that lie in just one triangle; n is the 15 triangles."""
from fractions import Fraction

PARAMS = {'n': 15}
ANSWER = 600
VARIANTS = [{'n': 10}]


def solve(n=15):
    leg = 98 - 6 * 14
    T = lambda k: Fraction(k * k, 2)
    end = T(leg) - T(leg - 6)
    inner = T(leg) - 2 * T(leg - 6) + T(leg - 12)
    return 2 * end + (n - 2) * inner


def check(n=15):
    leg, halves = 14, 0
    for x in range(6 * (n - 1) + leg):
        for y in range(leg):
            for part in (0, 1):                  # the lower left and the upper right half
                cover = sum(x >= 6 * k and x - 6 * k + y + part < leg for k in range(n))
                halves += cover == 1
    return Fraction(halves, 2)
