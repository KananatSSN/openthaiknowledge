"""ข้อ 14 — the pool holds 43200 L and fills at 2 − 0.4 − 0.25 = 1.35 L a minute: 32000 minutes, 22.2 days, so 23 whole days.

The answer is the days. Rates are in cm³ per minute. ``check`` fills day by day."""

from fractions import Fraction

PARAMS = {'dims': (400, 600, 180), 'inflow': 2000, 'leak1': (400, 1), 'leak2': (500, 2)}
ANSWER = 23
VARIANTS = [{'inflow': 3000}, {'leak2': (500, 1)}, {'dims': (300, 500, 150)}]


def solve(dims=(400, 600, 180), inflow=2000, leak1=(400, 1), leak2=(500, 2)):
    import math
    vol = dims[0] * dims[1] * dims[2]
    rate = inflow - Fraction(*leak1) - Fraction(*leak2)
    return math.ceil(vol / rate / (24 * 60))


def check(dims=(400, 600, 180), inflow=2000, leak1=(400, 1), leak2=(500, 2)):
    vol = dims[0] * dims[1] * dims[2]
    per_day = (inflow - leak1[0] / leak1[1] - leak2[0] / leak2[1]) * 24 * 60
    water, d = 0.0, 0
    while water < vol:
        water += per_day
        d += 1
    return d
