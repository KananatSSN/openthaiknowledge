"""ข้อ 27 — The divisors of 100.

``check`` looks through the table; n is the number."""
PARAMS = {'n': 100}
ANSWER = 9
VARIANTS = [{'n': 72}]


def solve(n=100):
    return sum(n % k == 0 for k in range(1, n + 1))


def check(n=100):
    return sum(n in range(r, r * n + 1, r) for r in range(1, n + 1))

