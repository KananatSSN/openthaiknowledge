"""ข้อ 48 — the midpoints 7, 12, 17, 22 give 1830/140 = 13 1/14, so k + a + b = 13 + 1 + 14 = 28.

``freq`` are the numbers of students. ``check`` averages all the marks of each class."""
from fractions import Fraction

PARAMS = {'freq': (40, 50, 30, 20)}
ANSWER = 28
VARIANTS = [{'freq': (10, 20, 30, 10)}, {'freq': (1, 2, 3, 5)}, {'freq': (12, 9, 5, 4)}]


def solve(freq):
    mean = 7 + Fraction(5 * (freq[1] + 2 * freq[2] + 3 * freq[3]), sum(freq))
    k = mean.numerator // mean.denominator
    part = mean - k
    assert part and k > 0
    return k + part.numerator + part.denominator


def check(freq):
    marks = [m for i, f in enumerate(freq) for m in range(5 + 5 * i, 10 + 5 * i) for _ in range(f)]
    k, rest = divmod(sum(marks), len(marks))
    a, b = next((a, b) for b in range(1, len(marks) + 1) for a in range(1, b) if a * len(marks) == rest * b)
    return k + a + b
