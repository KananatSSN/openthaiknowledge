"""ข้อ 25 — ∫₅¹⁰ (8x + 6) dx = 4·75 + 30 = 330 thousand baht.

``check`` adds the cost over short stretches of time."""

PARAMS = {'m': 8, 'c': 6, 'start': 5, 'end': 10}
ANSWER = 330000
VARIANTS = [{'m': 6}, {'start': 2}, {'c': 10, 'end': 8}]


def solve(m=8, c=6, start=5, end=10):
    return 1000 * (m * (end ** 2 - start ** 2) / 2 + c * (end - start))


def check(m=8, c=6, start=5, end=10):
    n = 1000
    w = (end - start) / n
    return 1000 * sum(m * (start + (i + 0.5) * w) + c for i in range(n)) * w
