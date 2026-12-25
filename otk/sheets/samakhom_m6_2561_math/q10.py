"""ข้อ 10 — with y = 2 cos(2π/7), the seventh roots of 1 add to 0 and give y³ + y² − 2y − 1 = 0: 8x³ + 4x² − 4x − 1.

The angle is 2π``k``/``n`` with n prime. The answer lists the choices with this root. ``solve`` works with powers of a root of 1; ``check``
puts the number in."""
import math

PARAMS = {'n': 7, 'k': 1}
ANSWER = (1,)
VARIANTS = [{'k': 3}, {'n': 3}, {'n': 5}]
CHOICES = ((8, 4, -4, -1), (8, -8, -2, 1), (8, -4, 4, -1), (8, 8, -2, -1))


def solve(n, k):
    out = []
    for i, (a, b, c, d) in enumerate(CHOICES, 1):
        # y = w + 1/w: y³ = w³ + 3w + 3/w + 1/w³ and y² = w² + 2 + 1/w²; the choice is (a/8)y³ + (b/4)y² + (c/2)y + d
        a, b, c = a // 8, b // 4, c // 2
        part = [0] * n
        for power, v in ((3, a), (-3, a), (1, 3 * a + c), (-1, 3 * a + c), (2, b), (-2, b), (0, 2 * b + d)):
            part[power * k % n] += v
        if len(set(part)) == 1:                           # only equal numbers of all n roots give 0
            out.append(i)
    return tuple(out)


def check(n, k):
    x = math.cos(2 * math.pi * k / n)
    return tuple(i for i, (a, b, c, d) in enumerate(CHOICES, 1) if abs(((a * x + b) * x + c) * x + d) < 1e-9)
