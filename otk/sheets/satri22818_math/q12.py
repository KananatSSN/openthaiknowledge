"""ข้อ 12 — 38% is 19 pupils, so 50 in all; the boat's unlabelled slice is 100 − 10 − 22 − 24 − 38 = 6% (3 pupils): 47 did not come
by boat.

The answer is the count. ``check`` counts pupils per slice."""

from fractions import Fraction

PARAMS = {'walk': 10, 'bus': 22, 'moto': 24, 'car': 38, 'car_n': 19}
ANSWER = 47
VARIANTS = [{'car_n': 38}, {'walk': 14}, {'car': 40, 'car_n': 20}]


def solve(walk=10, bus=22, moto=24, car=38, car_n=19):
    total = Fraction(car_n * 100, car)
    boat = 100 - walk - bus - moto - car
    v = total * (100 - boat) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(walk=10, bus=22, moto=24, car=38, car_n=19):
    n = next(n for n in range(1, 10 ** 4) if n * car == car_n * 100)
    slices = [walk, bus, moto, car]
    v = sum(Fraction(n * p, 100) for p in slices)
    return int(v) if v.denominator == 1 else float(v)
