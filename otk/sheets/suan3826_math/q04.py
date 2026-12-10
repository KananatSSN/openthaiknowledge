"""ข้อ 4 — ห.ร.ม.(490s, 11,550s) = 70s = 910, so s = 13; k = ค.ร.น.(150, 156) = 3,900 and k − s = 3,887.

The answer is k − s. ``check`` tries s."""

PARAMS = {'a': 490, 'b': 11550, 'g': 910, 'c': 150, 'd': 12}
ANSWER = 3887
VARIANTS = [{'g': 1050}, {'c': 100}, {'d': 6}]


def solve(a=490, b=11550, g=910, c=150, d=12):
    import math
    s = g // math.gcd(a, b)
    assert s * math.gcd(a, b) == g
    return math.lcm(c, d * s) - s


def check(a=490, b=11550, g=910, c=150, d=12):
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x
    s = next(s for s in range(1, 10 ** 4) if gcd(a * s, b * s) == g)
    k = next(m for m in range(c, 10 ** 7, c) if m % (d * s) == 0)
    return k - s
