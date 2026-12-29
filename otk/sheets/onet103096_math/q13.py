"""ข้อ 13 — r⁴ = 4 with r > 0, so r = √2.

``check`` halves an interval for r."""

PARAMS = {'n': 5, 'times': 4}
ANSWER = 2 ** 0.5
VARIANTS = [{'times': 16}, {'n': 4, 'times': 27}, {'n': 7, 'times': 8}]


def solve(n=5, times=4):
    return times ** (1 / (n - 1))


def check(n=5, times=4):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        r = (lo + hi) / 2
        a = 1.0
        for _ in range(n - 1):
            a *= r
        lo, hi = (r, hi) if a < times else (lo, r)
    return lo
