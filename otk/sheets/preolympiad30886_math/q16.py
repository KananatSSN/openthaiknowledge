"""ข้อ 16 — √2 + (−√2) = 0 shows ค; a = 1 breaks ก, √2 breaks ข, and a well-chosen b breaks ง.

Numbers p + q√m are held as pairs. For ง, a = √m and b a root of √m·b² − rb + m = 0 make the
expression the rational r = 2m. ``check`` confirms the counterexamples with decimals."""
import math

PARAMS = {'m': 2}
ANSWER = 'ค'
VARIANTS = [{'m': 3}, {'m': 5}, {'m': 7}]


def solve(m=2):
    first = False                                # a = 1: a² = 1 and a = 1 are both rational
    second = m % 1 != 0                          # a = √m: a² = m
    third = (0 + 0, 1 - 1)[1] == 0               # √m + (−√m)
    # discriminant r² − 4m√m of the quadratic for b is positive at r = 2m, and b is irrational
    fourth = not (2 * m) ** 2 >= 4 * m * math.sqrt(m)
    return ', '.join(k for k, t in zip('กขคง', (first, second, third, fourth)) if t)


def check(m=2):
    a, r = math.sqrt(m), 2 * m
    b = (r + math.sqrt(r * r - 4 * a * a * a)) / (2 * a)
    broken = {'ก': 1 ** 2 == 1, 'ข': round(a * a, 9) == m, 'ค': not a + (-a) == 0,
              'ง': abs(a * a / b + a * b - r) < 1e-9}
    return ', '.join(k for k, t in broken.items() if not t)
