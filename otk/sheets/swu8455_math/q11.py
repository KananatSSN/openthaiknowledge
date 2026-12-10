"""ข้อ 11 — equal distances at 40 and 60 mph average 2·40·60/(40 + 60) = 48 mph.

The answer is the average speed. ``check`` uses a 120-mile trip each way."""

from fractions import Fraction

PARAMS = {'v1': 40, 'v2': 60}
ANSWER = 48
VARIANTS = [{'v2': 120}, {'v1': 30}, {'v1': 20, 'v2': 80}]


def solve(v1=40, v2=60):
    v = Fraction(2 * v1 * v2, v1 + v2)
    return int(v) if v.denominator == 1 else float(v)


def check(v1=40, v2=60):
    d = 120
    v = 2 * d / (d / v1 + d / v2)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
