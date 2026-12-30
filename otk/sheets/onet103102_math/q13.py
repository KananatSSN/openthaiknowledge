"""ข้อ 13 — 36.995 lies nearer to 37.0 than to 36.9.

``check`` compares the distances to all tenths; m is the mean in thousandths."""
PARAMS = {'m': 36995}
ANSWER = 37.0
VARIANTS = [{'m': 36845}]


def solve(m=36995):
    return (m + 50) // 100 / 10


def check(m=36995):
    return min(range(1000), key=lambda k: abs(100 * k - m)) / 10

