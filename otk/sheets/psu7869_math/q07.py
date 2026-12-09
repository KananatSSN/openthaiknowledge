"""ข้อ 7 — a = 1.2, b = 0.12, c = 0.144, d = 0.833…: b < c < d < a.

The answer is the order, smallest first. ``solve`` uses exact fractions; ``check`` floats."""

from fractions import Fraction

PARAMS = {'a': (12, 10), 'b': (144, 1200), 'c': (144, 100), 'd': (10, 12)}
ANSWER = "bcda"
VARIANTS = [{'c': (144, 10000)}, {'d': (10, 7)}, {'b': (1, 2)}]
NOTE = 'c is 1.2 × 0.12 = 144/1000, stored as (144, 100) and divided by 10.'


def solve(a=(12, 10), b=(144, 1200), c=(144, 100), d=(10, 12)):
    v = {"a": Fraction(*a), "b": Fraction(*b), "c": Fraction(*c) / 10, "d": Fraction(*d)}
    return "".join(sorted(v, key=v.get))


def check(a=(12, 10), b=(144, 1200), c=(144, 100), d=(10, 12)):
    v = {"a": a[0] / a[1], "b": b[0] / b[1], "c": c[0] / c[1] / 10, "d": d[0] / d[1]}
    return "".join(sorted(v, key=v.get))
