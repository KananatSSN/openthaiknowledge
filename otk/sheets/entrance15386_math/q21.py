"""ข้อ 21 — T₁₃ = −16 and T₁₀ = 38.

``check`` writes the terms out."""
PARAMS = {'a': 200, 'd': -18}
ANSWER = 54
VARIANTS = [{'a': 146}, {'d': -20}]


def solve(a=200, d=-18):
    n = a // -d + 2                             # the first n with a + (n − 1)d < 0
    return abs((n - 10) * d)


def check(a=200, d=-18):
    t = [a + d * k for k in range(200)]
    return abs(next(x for x in t if x < 0) - t[9])
