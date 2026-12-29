"""ข้อ 47 — g = 55x² − 385x, least at 385/110.

``check`` tries tenths."""
PARAMS = {'n': 10}
ANSWER = 3.5
VARIANTS = [{'n': 7}, {'n': 4}]


def solve(n=10):
    return (2 * n + 1) / 6


def check(n=10):
    return min((k / 10 for k in range(-100, 101)), key=lambda x: sum(m * x * x - m * m * x for m in range(1, n + 1)))
