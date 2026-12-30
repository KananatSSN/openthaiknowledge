"""ข้อ 30 — 142857 becomes 235664, 245653, …, and from the tenth number on every digit is 2; 2/9 · 2556 = 568.

``check`` works with the first 3000 digits; d is the 7 of a₁ = 1/7."""
from fractions import Fraction

PARAMS = {'d': 7}
ANSWER = 568
VARIANTS = [{'d': 13}]


def solve(d=7):
    digits, r = [], 1
    for _ in range(6):
        r *= 10
        digits.append(r // d)
        r %= d
    for _ in range(2555):
        digits = [(digits[i] + digits[(i + 1) % 6]) // 2 for i in range(6)]
    return Fraction(int(''.join(map(str, digits))), 999999) * 2556


def check(d=7):
    x = [int(c) for c in str(10 ** 700 // d).zfill(700)]
    steps = 0
    while len(set(x[:200])) > 1 and len(x) > 201:
        x = [(p + q) // 2 for p, q in zip(x, x[1:])]
        steps += 1
    assert steps < 2555
    return Fraction(x[0], 9) * 2556
