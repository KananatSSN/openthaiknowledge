"""ข้อ 5 — 81 − 4a² < 0 needs a ≤ −5, so a = −5; as a root it must equal b/2, so b = −10 and a + b = −15.

The quadratic is a²x² + kx + 1. ``check`` steps down through the negative integers."""

PARAMS = {'k': 9}
ANSWER = -15
VARIANTS = [{'k': 8}, {'k': 5}, {'k': 21}]


def solve(k=9):
    return 3 * -(k // 2 + 1)                     # largest negative integer with 2|a| > k


def check(k=9):
    a = -1
    while k * k - 4 * a * a >= 0:
        a -= 1
    b = next(b for b in range(-200, 201) if (a * a * a * a + k * a + 1) * (2 * a - b) == 0)
    return a + b
