"""ข้อ 46 — (α − 1)³ + 2(α − 1) = 14 and (β − 1)³ + 2(β − 1) = −14: t³ + 2t is odd and increasing, so α + β = 2.

``check`` finds both roots; m is the centre of symmetry 1."""
PARAMS = {'m': 1}
ANSWER = 2
VARIANTS = [{'m': 3}]


def solve(m=1):
    return 2 * m


def check(m=1):
    def root(c):
        # x³ − 3mx² + (3m² + 2)x + c, increasing
        lo, hi = -100.0, 100.0
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if x ** 3 - 3 * m * x * x + (3 * m * m + 2) * x + c < 0 else (lo, x)
        return lo
    base = -m ** 3 - 2 * m
    if m == 1:
        assert (base - 14, base + 14) == (-17, 11)
    return round(root(base - 14) + root(base + 14), 9)
