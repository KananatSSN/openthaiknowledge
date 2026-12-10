"""ข้อ 1.8 — 1200 × 24 = 28,800 and 3850 ÷ 25 = 154: 28,954.

The answer is the value. ``check`` uses repeated addition and subtraction."""

PARAMS = {'a': (1200, 24), 'b': (3850, 25)}
ANSWER = 28954
VARIANTS = [{'a': (1500, 24)}, {'b': (5000, 25)}, {'a': (12, 12), 'b': (100, 4)}]


def solve(a=(1200, 24), b=(3850, 25)):
    return a[0] * a[1] + b[0] // b[1]


def check(a=(1200, 24), b=(3850, 25)):
    p = sum(a[0] for _ in range(a[1]))
    q, r = 0, b[0]
    while r >= b[1]:
        r -= b[1]
        q += 1
    return p + q
