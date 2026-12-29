"""ข้อ 29 — x² + 7x + 10 ≤ 0 on [−5, −2]; the least x is −5, an odd negative number.

The answer is the number of the choice. ``check`` scans a grid upwards."""
from math import sqrt

PARAMS = {'p': 7, 'q': 10}
ANSWER = '2'
VARIANTS = [{'p': 6, 'q': 8}, {'p': -6, 'q': 8}, {'p': -4, 'q': 3}]


def number(x):
    # even positive, odd negative, even negative, odd positive
    return {(True, True): '1', (False, False): '2', (True, False): '3', (False, True): '4'}[x % 2 == 0, x > 0]


def solve(p=7, q=10):
    return number((-p - sqrt(p * p - 4 * q)) / 2)


def check(p=7, q=10):
    least = next(x for x in (i / 100 for i in range(-3000, 3001)) if x * (x + p) + q <= 1e-9)
    return number(least)
