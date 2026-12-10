"""ข้อ 17 — 35, ?, 1,715, ?: the ratio over two steps is 1,715 ÷ 35 = 49 = 7², so it multiplies by 7: 245 and 12,005 (option 1).

The sequence is a, ?, c, ? with a constant whole-number ratio. The answer is (second term, fourth term). ``check`` tries ratios."""

PARAMS = {'a': 35, 'c': 1715}
ANSWER = (245, 12005)
VARIANTS = [{'c': 560}, {'a': 12, 'c': 108}, {'a': 4, 'c': 100}]


def solve(a=35, c=1715):
    import math
    r = math.isqrt(c // a)
    assert r * r * a == c
    return (a * r, c * r)


def check(a=35, c=1715):
    for k in range(2, 1000):
        if a * k * k == c:
            return (a * k, c * k)
    return None
