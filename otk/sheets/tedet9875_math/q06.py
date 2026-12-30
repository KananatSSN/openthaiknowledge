"""ข้อ 6 — 20% of the cost is 80 + 100.

``check`` tries the cost; p is the profit left."""
PARAMS = {'p': 100}
ANSWER = 900
VARIANTS = [{'p': 80}]


def solve(p=100):
    return (p + 80) * 100 // 20


def check(p=100):
    return next(c for c in range(5, 5000, 5) if c * 6 // 5 - 80 == c + p)

