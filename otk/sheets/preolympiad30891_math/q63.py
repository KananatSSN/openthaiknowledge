"""ข้อ 63 — Group as a(x + y − z) + b(x + y − z) = (a + b)(x + y − z).

The answer is the option equal to the sum at sample values. ``check`` tests the options at many points."""
from itertools import product

PARAMS = {'a': 2, 'b': 3, 'x': 5, 'y': 7, 'z': 11}
ANSWER = 'ก'
VARIANTS = [{'a': 4}, {'z': 2}, {'b': -5, 'x': 1}]
OPTIONS = {'ก': lambda a, b, x, y, z: (a + b) * (x + y - z), 'ข': lambda a, b, x, y, z: (a - b) * (x + y - z),
           'ค': lambda a, b, x, y, z: (a - b) * (x + y + z), 'ง': lambda a, b, x, y, z: (a + b) * (x - y + z)}


def total(a, b, x, y, z):
    return a * x + a * y - a * z + b * x + b * y - b * z


def solve(a=2, b=3, x=5, y=7, z=11):
    return ', '.join(k for k, f in OPTIONS.items() if f(a, b, x, y, z) == total(a, b, x, y, z))


def check(a=2, b=3, x=5, y=7, z=11):
    points = list(product((0, 1, -2), repeat=5)) + [(a, b, x, y, z)]
    return ', '.join(k for k, f in OPTIONS.items() if all(f(*p) == total(*p) for p in points))
