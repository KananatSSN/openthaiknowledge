"""ข้อ 4 — Divisors of 10⁹⁹ number 100², those of 10⁹⁸ number 99²: 199.

``check`` counts the exponent pairs that contain a 99."""
PARAMS = {'n': 99}
ANSWER = 199
VARIANTS = [{'n': 50}]


def solve(n=99):
    return (n + 1) ** 2 - n ** 2


def check(n=99):
    return sum(max(i, j) == n for i in range(n + 1) for j in range(n + 1))
