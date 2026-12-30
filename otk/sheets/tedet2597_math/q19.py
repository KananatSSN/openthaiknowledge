"""ข้อ 19 — k² − 5k + 6 = 0 with k ≠ 2, so k = 3: 4, 9, 25 and 49.

``check`` counts the divisors; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 4
VARIANTS = [{'n': 200}]


def solve(n=100):
    return sum(p * p < n for p in range(2, n) if all(p % d for d in range(2, p)))


def check(n=100):
    k = next(k for k in range(1, 50) if k != 2 and (k - 2) + (k * k - 8) - 2 * (3 * k - 8) == 0)
    return sum(sum(m % d == 0 for d in range(1, m + 1)) == k for m in range(1, n))

