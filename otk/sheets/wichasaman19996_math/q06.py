"""ข้อ 6 — 2 + 2² + … + 2ⁿ = 2ⁿ⁺¹ − 2 = 510, so 2ⁿ⁺¹ = 512 and n = 8.

The answer is n with r + r² + … + rⁿ = total. ``check`` adds powers until it reaches the total."""

import math

PARAMS = {'r': 2, 'total': 510}
ANSWER = 8
VARIANTS = [{'total': 2046}, {'r': 3, 'total': 1092}, {'r': 5, 'total': 155}]


def solve(r=2, total=510):
    return round(math.log(total * (r - 1) / r + 1, r))


def check(r=2, total=510):
    s, n, term = 0, 0, 1
    while s < total:
        n += 1
        term *= r
        s += term
    assert s == total
    return n
