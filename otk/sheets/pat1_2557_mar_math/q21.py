"""ข้อ 21 — (x − 1)(y + 4) = 17 and 17 has 4 whole divisors: ±1, ±17.

The equation is xy − c = y − kx. ``check`` tries every x near the solutions."""
PARAMS = {'c': 21, 'k': 4}
ANSWER = 4
VARIANTS = [{'c': 10}, {'c': 13}, {'k': 3}]


def solve(c, k):
    n = abs(c - k)
    return 2 * sum(n % d == 0 for d in range(1, n + 1))


def check(c, k):
    return sum(x * y - c == y - k * x for x in range(-60, 61) for y in range(-60, 61))
