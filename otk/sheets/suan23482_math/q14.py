"""ข้อ 14 — this year's 15,000 L fill tanks of 0.2 × 0.3 × 0.5 m³ = 30 L: 500 tanks.

The answer is the tanks. Sizes are in centimetres. ``check`` fills tank by tank."""

from fractions import Fraction

PARAMS = {'dims': (20, 30, 50), 'last': 12000, 'up': 25}
ANSWER = 500
VARIANTS = [{'up': 50}, {'last': 9000}, {'dims': (20, 30, 25)}]


def solve(dims=(20, 30, 50), last=12000, up=25):
    vol = Fraction(dims[0] * dims[1] * dims[2], 1000)
    v = Fraction(last * (100 + up), 100) / vol
    return int(v) if v.denominator == 1 else float(v)


def check(dims=(20, 30, 50), last=12000, up=25):
    tank = dims[0] * dims[1] * dims[2] / 1000
    left, n = last * (1 + up / 100), 0
    while left > 1e-9:
        left -= tank
        n += 1
    return n
