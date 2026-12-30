"""ข้อ 26 — 11 of 100.

``check`` scales both reasons apart; n is the new number."""
PARAMS = {'n': 500}
ANSWER = 55
VARIANTS = [{'n': 400}]


def solve(n=500):
    return (6 + 5) * n // (30 + 25 + 20 + 15 + 10)


def check(n=500):
    times = next(k for k in range(1, n) if 100 * k == n)
    return sum([6] * times) + sum([5] * times)

