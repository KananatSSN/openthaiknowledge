"""ข้อ 15 — a + b = 7 and 10a + b + 9 = 10b + a give a = 3, b = 4: 34 (option 1).

The answer is the number for digit sum s and added amount k. ``check`` tries two-digit numbers."""

from fractions import Fraction

PARAMS = {'s': 7, 'k': 9}
ANSWER = 34
VARIANTS = [{'s': 9}, {'k': 27}, {'s': 11, 'k': 9}]


def solve(s=7, k=9):
    # b - a = k / 9
    d = Fraction(k, 9)
    a = (s - d) / 2
    b = a + d
    v = 10 * a + b
    return int(v) if v.denominator == 1 else float(v)


def check(s=7, k=9):
    for n in range(10, 100):
        a, b = divmod(n, 10)
        if a + b == s and n + k == 10 * b + a:
            return n
    return None
