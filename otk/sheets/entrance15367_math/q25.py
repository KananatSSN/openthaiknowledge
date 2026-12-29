"""ข้อ 25 — C = (3, −2) + ⅔(−1, 7) = (7/3, 8/3).

``check`` looks for the point of AB at the right distance from A."""
from fractions import Fraction as F

PARAMS = {'t': F(2, 3)}
ANSWER = F(113, 9)
VARIANTS = [{'t': F(1, 3)}, {'t': F(1, 2)}]


def solve(t=F(2, 3)):
    return (3 - t) ** 2 + (-2 + 7 * t) ** 2


def check(t=F(2, 3)):
    # OC = (1 − t)OA + tOB, with the lengths and the dot product of OA and OB
    aa, bb, ab = 9 + 4, 4 + 25, 3 * 2 - 2 * 5
    return (1 - t) ** 2 * aa + t * t * bb + 2 * t * (1 - t) * ab
