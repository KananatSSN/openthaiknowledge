"""ข้อ 3 — f(10) = f(g(5)) = 5² − 1 = 24, and halving it undoes g.

``check`` writes f(t) = (t/2)² − 1 and searches for the number g sends there."""
PARAMS = {'m': 2, 'x': 10}
ANSWER = 12
VARIANTS = [{'x': 6}, {'m': 4, 'x': 12}]


def solve(m=2, x=10):
    return ((x / m) ** 2 - 1) / m


def check(m=2, x=10):
    return next(i / 16 for i in range(-1600, 1601) if m * m * (m * i / 16 + 1) == x * x)
