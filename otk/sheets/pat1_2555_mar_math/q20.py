"""ข้อ 20 — 20 and 30 are both 5 from the mean 25, which stays: the variance is (30·25 + 25 + 25)/32 = 25 and the s.d. is 5.

``n``, ``sd`` and ``new`` are the 30, 5 and the two new marks. ``check`` builds a class of n marks."""
import math

PARAMS = {'n': 30, 'sd': 5, 'new': (20, 30)}
ANSWER = 5
VARIANTS = [{'new': (25, 25)}, {'n': 10, 'new': (30, 35)}, {'sd': 2}]


def solve(n, sd, new):
    total, square = 25 * n + sum(new), n * (sd * sd + 625) + sum(v * v for v in new)
    m = n + len(new)
    return math.sqrt(square / m - (total / m) ** 2)


def check(n, sd, new):
    marks = [25 + sd, 25 - sd] * (n // 2) + list(new)
    mean = sum(marks) / len(marks)
    return math.sqrt(sum((v - mean) ** 2 for v in marks) / len(marks))
