"""ข้อ 9 — Squaring adds no new primes, so ค holds; x = y breaks ก and ข, and (3, 1) breaks ง.

The answer lists what holds for x, y ≤ n. ``check`` lists divisors and multiples."""
import math

PARAMS = {'n': 12}
ANSWER = 'ค'
VARIANTS = [{'n': 5}, {'n': 8}, {'n': 16}]


def solve(n=12):
    R = [(x, y) for x in range(1, n + 1) for y in range(1, n + 1)]
    rules = {'ก': lambda x, y: math.gcd(x, y) < math.lcm(x, y),
             'ข': lambda x, y: (math.gcd(x, y) == math.lcm(x, y)) == (x != y),
             'ค': lambda x, y: math.gcd(x, y) != 1 or math.gcd(x * x, y * y) == 1,
             'ง': lambda x, y: math.gcd(x, y) != 1 or math.gcd(x + y, x - y) == 1}
    return ', '.join(k for k, r in rules.items() if all(r(x, y) for x, y in R))


def check(n=12):
    def hcf(x, y):
        return max(d for d in range(1, x + 1) if x % d == 0 and y % d == 0)

    keep = {k: True for k in 'กขคง'}
    for x in range(1, n + 1):
        for y in range(1, n + 1):
            g = hcf(x, y)
            m = next(m for m in range(x, x * y + 1, x) if m % y == 0)
            facts = (g < m, (g == m) == (x != y), g > 1 or hcf(x * x, y * y) == 1, g > 1 or hcf(x + y, abs(x - y)) == 1)
            for k, f in zip('กขคง', facts):
                keep[k] = keep[k] and f
    return ', '.join(k for k, t in keep.items() if t)
