"""ข้อ 5 — a = 1, b = −2 breaks (ก), and c = 0 breaks (ข), so neither statement holds.

``positive`` limits a, b and c to positive numbers. The answer lists the statements that always hold. ``check`` tries whole numbers."""
from itertools import product

PARAMS = {'positive': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'positive': True}]


def solve(positive=False):
    return 'ก, ข' if positive else 'ไม่มี'


def check(positive=False):
    numbers = range(1, 5) if positive else range(-4, 5)
    true = ['ก'] if all(a ** 3 < b ** 3 for a, b in product(numbers, repeat=2) if abs(a) < abs(b)) else []
    if all(a == b for a, b, c in product(numbers, repeat=3) if a * c == b * c):
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'
