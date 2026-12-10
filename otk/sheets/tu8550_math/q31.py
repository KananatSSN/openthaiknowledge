"""ข้อ 31 — the 5 : 2 : 3 mix costs (160 + 100 + 180)/10 = 44 a kilogram; 25% profit makes 55 baht.

The answer is the price. ``check`` mixes kilogram by kilogram."""

from fractions import Fraction

PARAMS = {'prices': (32, 50, 60), 'ratio': (5, 2, 3), 'profit': 25}
ANSWER = 55
VARIANTS = [{'profit': 50}, {'ratio': (3, 3, 4)}, {'prices': (30, 50, 70)}]
TOL = 1e-6


def solve(prices=(32, 50, 60), ratio=(5, 2, 3), profit=25):
    cost = Fraction(sum(p * r for p, r in zip(prices, ratio)), sum(ratio))
    v = cost * (100 + profit) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(prices=(32, 50, 60), ratio=(5, 2, 3), profit=25):
    bag = []
    for p, r in zip(prices, ratio):
        bag += [p] * r
    v = sum(bag) / len(bag) * (1 + profit / 100)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
