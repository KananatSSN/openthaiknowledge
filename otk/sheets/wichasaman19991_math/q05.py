"""ข้อ 5 — 3∛4 − 2∛4 = ∛4 over (0.002)^(2/3) = ∛4/100 gives 100.

The expression is (∛a + ∛(−b))/d^(2/3). ``check`` finds each cube root by bisection."""

PARAMS = {'a': 108, 'b': 32, 'd': 0.002}
ANSWER = 100
VARIANTS = [{'a': 256}, {'d': 0.016}, {'a': 54, 'b': 16, 'd': 0.004}]


def solve(a=108, b=32, d=0.002):
    return (a ** (1 / 3) - b ** (1 / 3)) / d ** (2 / 3)


def check(a=108, b=32, d=0.002):
    def cbrt(v):
        lo, hi = -100.0, 100.0
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid ** 3 < v else (lo, mid)
        return (lo + hi) / 2

    return (cbrt(a) + cbrt(-b)) / cbrt(d * d)
