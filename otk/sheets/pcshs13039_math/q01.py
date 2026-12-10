"""ข้อ 1.1 — ห.ร.ม.(6n, 15n) = 3n = 6 gives n = 2; m = ค.ร.น.(9, 24) = 72 and m − 15n = 42.

The answer is m − 15n. ``check`` tries every n."""

PARAMS = {'g': 6, 'a': 9, 'b': 12}
ANSWER = 42
VARIANTS = [{'g': 9}, {'a': 8}, {'g': 3, 'b': 10}]


def solve(g=6, a=9, b=12):
    import math
    n = g // 3
    m = a * b * n // math.gcd(a, b * n)
    return m - 15 * n


def check(g=6, a=9, b=12):
    import math
    for n in range(1, 1000):
        if math.gcd(6 * n, 15 * n) == g:
            return math.lcm(a, b * n) - 15 * n
    return None
