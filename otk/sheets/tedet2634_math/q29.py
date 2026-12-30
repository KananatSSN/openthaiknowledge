"""ข้อ 29 — 32, then 52, then 77.

``check`` works backwards from the end; s is the 64 sweets."""
from fractions import Fraction

PARAMS = {'s': 64}
ANSWER = 77
VARIANTS = [{'s': 128}]


def solve(s=64):
    have = [s, s, s]
    for k in range(3):
        part = have[k] // 4
        have = [v + part for v in have]
        have[k] -= 3 * part
    return have[0]


def check(s=64):
    # the first player keeps a half and then gets a quarter of what each other player holds
    first = Fraction(s, 2)
    second = s + Fraction(s, 4)
    third = second + second / 4
    return first + second / 4 + third / 4

