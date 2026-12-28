"""ข้อ 59 — The sides are 5, 12, 13, so cos A = 12/13.

Legs p (opposite A) and q. Sides enclosing A are 12k and 13k, so 25 and 60 cannot enclose A. The answer
lists the true options with the printed 12/13, 5 : 13 and 25 : 60. ``check`` goes through the angle."""
import math

PARAMS = {'p': 5, 'q': 12}
ANSWER = 'ก'
VARIANTS = [{'p': 12, 'q': 5}, {'p': 5, 'q': 13}, {'p': 3, 'q': 4}]


def solve(p=5, q=12):
    h2 = p * p + q * q
    truth = {'ก': (13 * q) ** 2 == 144 * h2, 'ข': (13 * p) ** 2 == 144 * h2, 'ค': {p, q} == {5, 13},
             'ง': (60 * q) ** 2 == 25 ** 2 * h2}
    return ', '.join(k for k, t in truth.items() if t)


def check(p=5, q=12):
    a = math.atan2(p, q)
    truth = {'ก': math.isclose(math.cos(a), 12 / 13), 'ข': math.isclose(math.sin(a), 12 / 13),
             'ค': math.isclose(math.tan(a), 5 / 13) or math.isclose(math.tan(a), 13 / 5),
             'ง': math.isclose(math.cos(a), 25 / 60)}
    return ', '.join(k for k, t in truth.items() if t)
