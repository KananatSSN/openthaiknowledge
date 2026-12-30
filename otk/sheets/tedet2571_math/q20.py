"""ข้อ 20 — Counts the divisors of 1 to 6.

``check`` throws both dice; n is the number of faces."""
PARAMS = {'n': 6}
ANSWER = 14
VARIANTS = [{'n': 8}]


def solve(n=6):
    return sum(n // a for a in range(1, n + 1))


def check(n=6):
    return sum(b % a == 0 for a in range(1, n + 1) for b in range(1, n + 1))

