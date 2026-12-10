"""ข้อ 8 — between k² and (k + 1)² exactly 10 − k factors are negative, so P(n) < 0 for odd k: 2 + 6 + 10 + 14 + 18 = 50 integers.

The answer is the count for squares 1² to m². ``check`` evaluates the sign for every n."""

PARAMS = {'m': 10}
ANSWER = 50
VARIANTS = [{'m': 5}, {'m': 8}, {'m': 11}]


def solve(m=10):
    return sum(2 * k for k in range(1, m) if (m - k) % 2 == 1)


def check(m=10):
    tot = 0
    for n in range(1, (m + 1) ** 2):
        neg = sum(1 for k in range(1, m + 1) if n - k * k < 0)
        zero = any(n == k * k for k in range(1, m + 1))
        tot += (not zero) and neg % 2 == 1
    return tot
