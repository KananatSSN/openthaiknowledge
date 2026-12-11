"""ข้อ 7 — the combined mean weighs each room by its size: (22·17 + 23·16 + 25·14 + 30·15)/100 = 1542/100 = 15.42 kg.

``rooms`` are (students, mean). ``check`` lists every pupil's weight (each at the room mean) and averages."""
from fractions import Fraction
from statistics import mean

PARAMS = {'rooms': ((22, 17), (23, 16), (25, 14), (30, 15))}
ANSWER = Fraction(1542, 100)
VARIANTS = [{'rooms': ((10, 20), (30, 10))}, {'rooms': ((5, 12), (5, 13), (10, 15))},
            {'rooms': ((22, 18), (23, 16), (25, 14), (30, 15))}]


def solve(rooms=((22, 17), (23, 16), (25, 14), (30, 15))):
    return Fraction(sum(n * m for n, m in rooms), sum(n for n, _ in rooms))


def check(rooms=((22, 17), (23, 16), (25, 14), (30, 15))):
    return mean(Fraction(m) for n, m in rooms for _ in range(n))
