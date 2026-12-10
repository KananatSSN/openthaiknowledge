"""ข้อ 1 — a · 24 = ห.ร.ม. × ค.ร.น. = 6 · 360, so a = 90 (and (90, 24) = 6, [90, 24] = 360).

The answer is a. ``check`` tries every a up to the ค.ร.น."""

import math

PARAMS = {'g': 6, 'lcm': 360, 'b': 24}
ANSWER = 90
VARIANTS = [{'g': 4, 'lcm': 240, 'b': 16}, {'g': 3, 'lcm': 210, 'b': 21}, {'b': 30, 'g': 6, 'lcm': 180}]


def solve(g=6, lcm=360, b=24):
    a = g * lcm // b
    return a if math.gcd(a, b) == g and math.lcm(a, b) == lcm else None


def check(g=6, lcm=360, b=24):
    found = [a for a in range(1, lcm + 1) if math.gcd(a, b) == g and math.lcm(a, b) == lcm]
    return found[0] if len(found) == 1 else None
