"""ข้อ 2.1 — ค.ร.น. = 2·ห.ร.ม. and their sum is 138, so ห.ร.ม. = 46 and ค.ร.น. = 92; with 46 as one number the other is 92.

The answer is the second number. ``check`` tries every number."""

from fractions import Fraction

PARAMS = {'first': 46, 'k': 2, 's': 138}
ANSWER = 92
VARIANTS = [{'k': 3, 's': 184}, {'first': 23, 's': 69}, {'k': 5, 'first': 46, 's': 276}]


def solve(first=46, k=2, s=138):
    g = Fraction(s, k + 1)
    lc = k * g
    v = g * lc / first
    return int(v) if v.denominator == 1 else float(v)


def check(first=46, k=2, s=138):
    import math
    out = [b for b in range(1, 10 ** 5) if math.lcm(first, b) == k * math.gcd(first, b) and math.lcm(first, b) + math.gcd(first, b) == s]
    return out[0] if len(out) == 1 else tuple(out)
