"""ข้อ 12 — 28² + 45² = 53², so A and C are complementary and t = 1.

``check`` finds the angles with the law of cosines; c is the side AB."""
from math import acos, sin

PARAMS = {'c': 28}
ANSWER = 't = 1'
VARIANTS = [{'c': 30}]


def solve(c=28):
    # t = 1 + cos B cos(A − C), and cos(A − C) > 0 here
    gap = c * c + 45 * 45 - 53 * 53
    return 't = 1' if gap == 0 else 't > 1' if gap > 0 else 't < 1'


def check(c=28):
    A = acos((c * c + 53 * 53 - 45 * 45) / (2 * c * 53))
    C = acos((45 * 45 + 53 * 53 - c * c) / (2 * 45 * 53))
    t = sin(A) ** 2 + sin(C) ** 2
    return 't = 1' if abs(t - 1) < 1e-9 else 't > 1' if t > 1 else 't < 1'
