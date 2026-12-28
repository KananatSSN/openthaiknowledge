"""ข้อ 44 — (4·64³)^(1/6)·(4·64)^(1/3) = |a|·b^(5/6) = 2·32 = 64. No option fits: all four are negative.

The option −64 comes from simplifying to a·b^(5/6) without |a|. ``check`` finds each root by bisection."""

PARAMS = {'a': -2, 'b': 64}
ANSWER = 64
VARIANTS = [{'a': -5}, {'a': 3}, {'a': -1, 'b': 729}]


def solve(a=-2, b=64):
    return abs(a) * b ** (5 / 6)


def check(a=-2, b=64):
    def root(v, n):
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid ** n < v else (lo, mid)
        return (lo + hi) / 2

    return root(a * a * b ** 3, 6) * root(a * a * b, 3)
