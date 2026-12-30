"""ข้อ 25 — The terms are k(100 − k), so the sum is 100 · 55 − 385 = 5115.

``check`` adds the products; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 5115
VARIANTS = [{'n': 50}]


def solve(n=100):
    return n * 55 - 385


def check(n=100):
    return sum(k * j for k, j in zip(range(1, 11), range(n - 1, n - 11, -1)))

