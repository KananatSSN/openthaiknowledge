"""ข้อ 11 — f′ = (x² + 1)^(−3/2) > 0, so there is no extreme value; the integrand is 1 − 1/√x and the integral 8 − 4 = 4. Both are false.

``p`` = 1 is the power of x on top of f and ``v`` the claimed 2. The answer is ((1), (2)). ``check`` samples f and uses Simpson's rule."""
import math

PARAMS = {'p': 1, 'v': 2}
ANSWER = (False, False)
VARIANTS = [{'p': 2}, {'v': 4}, {'p': 4, 'v': 4}]


def solve(p, v):
    return p % 2 == 0, v == 8 - 2 * (3 - 1)


def check(p, v):
    f = [(k / 10) ** p / math.sqrt((k / 10) ** 2 + 1) for k in range(-300, 301)]
    turns = any((b - a) * (c - b) < 0 for a, b, c in zip(f, f[1:], f[2:]))
    g = lambda x: (x - 1) / (x + math.sqrt(x))
    n = 2000
    total = 8 / n / 3 * sum(g(1 + 8 * k / n) * (1 if k in (0, n) else 4 if k % 2 else 2) for k in range(n + 1))
    return turns, abs(total - v) < 1e-6
