"""ข้อ 13 — with g = (a, b) and [a, b] = gk: g²k = 384 and g(k − 1) = 40, so g = 8, k = 6 and [a, b] = 48.

The answer is the ค.ร.น. (None unless unique). ``check`` tries every factor pair of ab."""

import math

PARAMS = {'product': 3 * 2 ** 7, 'gap': 5 * 2 ** 3}
ANSWER = 48
VARIANTS = [{'product': 2 * 5 ** 2 * 3, 'gap': 25}, {'product': 4 * 9 * 10, 'gap': 54},
            {'product': 49 * 6, 'gap': 35}]


def solve(product=384, gap=40):
    found = []
    for g in range(1, math.isqrt(product) + 1):
        if product % (g * g) == 0 and g * (product // (g * g) - 1) == gap:
            found.append(product // g)
    return found[0] if len(found) == 1 else None


def check(product=384, gap=40):
    found = {math.lcm(a, product // a) for a in range(1, product + 1) if product % a == 0
             and math.lcm(a, product // a) - math.gcd(a, product // a) == gap}
    return found.pop() if len(found) == 1 else None
