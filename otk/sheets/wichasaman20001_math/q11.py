"""ข้อ 11 — |z̄ − 1| = |z − 1|, so the modulus term is 1 (z ≠ 1): z = −4 + 2i and |z| = √20 = 2√5.

The answer is |z| when z + |(z̄ − 1)/(z − 1)| = w. ``check`` iterates z = w − |(z̄ − 1)/(z − 1)| from a start
point to its fixed point."""

import math

PARAMS = {'w': (-3, 2)}
ANSWER = 2 * math.sqrt(5)
VARIANTS = [{'w': (5, -1)}, {'w': (0, 3)}, {'w': (2, 2)}]


def solve(w=(-3, 2)):
    return math.hypot(w[0] - 1, w[1])


def check(w=(-3, 2)):
    z = complex(7, 7)
    for _ in range(50):
        z = complex(*w) - abs((z.conjugate() - 1) / (z - 1))
    return abs(z)
