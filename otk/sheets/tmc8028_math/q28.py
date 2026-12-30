"""ข้อ 28 — The stairs move twice as many steps for Manee: n − 9 = 2(n − 25), so n = 41.

``check`` tries the numbers of steps; k is how many times longer Manee takes."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 41
VARIANTS = [{'k': 3}]


def solve(k=2):
    return (25 * k - 9) // (k - 1)


def check(k=2):
    for n in range(26, 1000):
        speed = Fraction(n - 25)                                # steps the stairs move while Nopparat walks
        if 9 + k * speed == n:
            return n
    return None

