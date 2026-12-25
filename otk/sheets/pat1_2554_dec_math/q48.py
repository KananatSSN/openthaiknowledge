"""ข้อ 48 — the mean is 12, so Σ(xᵢ − 10)² = N(8² + 2²) = 68N = 5440 and N = 80.

``sd`` is the 8, ``about`` the 10 and ``total`` the 5440. ``check`` adds pairs 12 ± 8 until the total is reached."""
from fractions import Fraction

PARAMS = {'sd': 8, 'about': 10, 'total': 5440}
ANSWER = 80
VARIANTS = [{'total': 6800}, {'about': 12, 'total': 640}, {'sd': 3, 'about': 13, 'total': 200}]


def solve(sd, about, total):
    return Fraction(total, sd * sd + (12 - about) ** 2)


def check(sd, about, total):
    data, value = [], 0
    while value < total:
        for x in (12 + sd, 12 - sd):
            data.append(x)
            value += (x - about) ** 2
    return len(data) if value == total else None
