"""ข้อ 17 — 36 = 2 · 3 · 6.

``check`` tries the tens digit; k is the 2 and g the difference of the digits."""
PARAMS = {'k': 2, 'g': 3}
ANSWER = 36
VARIANTS = [{'k': 3, 'g': 4}]


def solve(k=2, g=3):
    return next(n for n in range(10, 100) if n % 10 - n // 10 == g and n == k * (n // 10) * (n % 10))


def check(k=2, g=3):
    return next(11 * a + g for a in range(1, 10 - g) if 11 * a + g == k * a * (a + g))

