"""ข้อ 40 — the variance of x is 170/10 − (40/10)² = 1, and 2(x + 3) multiplies it by 4.

``s`` and ``q`` are Σ(x − 4) and Σ(x − 4)², ``k`` the multiplier. ``check`` builds ten numbers with those sums,
transforms them and takes the variance from its definition."""
import math
from fractions import Fraction

PARAMS = {'n': 10, 's': 40, 'q': 170, 'k': 2}
ANSWER = 4
VARIANTS = [{'q': 250}, {'k': 3, 's': 30}, {'n': 8, 's': 16, 'q': 40, 'k': 5}]


def solve(n, s, q, k):
    return k * k * (Fraction(q, n) - Fraction(s, n) ** 2)


def check(n, s, q, k):
    m = s / n
    dev = math.sqrt(q / n - m * m)
    xs = [4 + m + (dev if i % 2 else -dev) for i in range(n)]
    assert min(xs) > 0 and abs(sum((x - 4) ** 2 for x in xs) - q) < 1e-9
    ys = [k * (x + 3) for x in xs]
    mean = sum(ys) / n
    return sum((y - mean) ** 2 for y in ys) / n
