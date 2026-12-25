"""ข้อ 3 — for n the number under the root is 92 − 7n², a square only for n = ±2: (5, 2), (−3, 2), (3, −2) and (−5, −2). Four pairs.

The key prints ค (6), but its own working counts four, choice 2. ``v`` is the 23. ``check`` tries all pairs."""
import math

PARAMS = {'v': 23}
ANSWER = 4
VARIANTS = [{'v': 1}, {'v': 16}, {'v': 5}]


def solve(v):
    count = 0
    n = 0
    while 7 * n * n <= 4 * v:
        d = 4 * v - 7 * n * n
        r = math.isqrt(d)
        if r * r == d and (n + r) % 2 == 0:
            count += (1 if r == 0 else 2) * (1 if n == 0 else 2)
        n += 1
    return count


def check(v):
    return sum(m * m - m * n + 2 * n * n == v for m in range(-4 * v, 4 * v + 1) for n in range(-2 * v, 2 * v + 1))
