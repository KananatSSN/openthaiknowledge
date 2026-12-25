"""ข้อ 49 — the item contradicts itself and the key prints "-": x ∗ d = x for every x needs a = b = 0 and cd = 1, but 1 ∗ 2 = 2c = 3 and 2 ∗ 3 = 6c = 4.

``one`` and ``two`` are the 3 and 4; with two = 3·one > 0 there is an answer. ``check`` looks for c and d."""
from fractions import Fraction

PARAMS = {'one': 3, 'two': 4}
ANSWER = 'ไม่มีคำตอบ'
VARIANTS = [{'two': 9}, {'one': 2, 'two': 6}, {'one': -2, 'two': -6}]


def solve(one, two):
    c = Fraction(one, 2)
    if 6 * c != two or c <= 0:
        return 'ไม่มีคำตอบ'
    return 3 * c + 4 / c


def check(one, two):
    # a and b from the two values for each c; then x ∗ d = x at 0, 1, −1 and 2
    for n in range(-120, 121):
        c = Fraction(n, 12)
        # a + 4b = one − 2c, 4a + 9b = two − 6c
        p, q = one - 2 * c, two - 6 * c
        b = (4 * p - q) / 7
        a = p - 4 * b
        if c and all(a * x * x + b / c ** 2 + x == x for x in (0, 1, -1, 2)) and 1 / c > 0:
            return a + 2 * b + 3 * c + 4 / c
    return 'ไม่มีคำตอบ'
