"""ข้อ 16 — the squares are least at the mean, so Σx = 150 and Σ(2x + 5) = 300 + 50.

``check`` uses a list of ten numbers for which M = 15 gives the least sum."""
PARAMS = {'m': 15, 'n': 10, 'a': 2, 'b': 5}
ANSWER = 350
VARIANTS = [{'m': 12}, {'a': 3, 'b': -1}]


def solve(m=15, n=10, a=2, b=5):
    return n * (a * m + b)


def check(m=15, n=10, a=2, b=5):
    data = [m + d for d in range(-(n // 2), n // 2 + 1) if d]
    best = min(range(0, 400), key=lambda g: sum((x - g / 10) ** 2 for x in data))
    assert best == 10 * m and len(data) == n
    return sum(a * x + b for x in data)
