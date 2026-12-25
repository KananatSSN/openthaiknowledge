"""ข้อ 16 — 1² + … + 5² = 55 = 1 + 2 + … + 10, and 5 and 14 are not such sums: p = 5 and the sum of cubes is 15² = 225.

``e`` is the power 2. ``solve`` tests 8s + 1 for a square; ``check`` lists the sums 1 + … + n."""
import math

PARAMS = {'e': 2}
ANSWER = 225
VARIANTS = [{'e': 1}, {'e': 3}, {'e': 0}]


def solve(e):
    p, s = 1, 1
    while True:
        p += 1
        s += p ** e
        if all(p % d for d in range(2, p)) and math.isqrt(8 * s + 1) ** 2 == 8 * s + 1:
            return (p * (p + 1) // 2) ** 2


def check(e):
    sums = {n * (n + 1) // 2 for n in range(1, 3000)}
    primes = [p for p in range(2, 60) if all(p % d for d in range(2, p))]
    p = next(p for p in primes if sum(k ** e for k in range(1, p + 1)) in sums)
    return sum(k ** 3 for k in range(1, p + 1))
