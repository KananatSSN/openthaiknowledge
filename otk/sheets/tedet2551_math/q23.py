"""ข้อ 23 — Ten hens lay 10 eggs every two days.

``check`` collects the eggs; e is the 50 eggs."""
from fractions import Fraction

PARAMS = {'e': 50}
ANSWER = 10
VARIANTS = [{'e': 80}]


def solve(e=50):
    return 2 * Fraction(e, 10)


def check(e=50):
    days = eggs = 0
    while eggs < e:
        days += 2
        eggs += 10
    return days

