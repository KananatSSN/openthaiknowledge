"""ข้อ 33 — 480 maths and 320 other books; when maths is half of the shelf it equals the 320 others.

The answer is the maths books left. ``check`` sells one book at a time."""

from fractions import Fraction

PARAMS = {'n': 800, 'maths': 60, 'after': 50}
ANSWER = 320
VARIANTS = [{'after': 36}, {'maths': 70}, {'n': 1000, 'after': 20}]


def solve(n=800, maths=60, after=50):
    other = Fraction(n * (100 - maths), 100)
    v = other * after / (100 - after)
    return int(v) if v.denominator == 1 else float(v)


def check(n=800, maths=60, after=50):
    m = n * maths // 100
    other = n - m
    while m * 100 > after * (m + other):
        m -= 1
    return m
