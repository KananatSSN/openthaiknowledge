"""ข้อ 36 — Each of the 9 students takes one of the other two buses with chance 2/3: (2/3)⁹.

``check`` counts the ways for the students one at a time."""
from fractions import Fraction

PARAMS = {'buses': 3, 'students': 9}
ANSWER = (2 / 3) ** 9
VARIANTS = [{'students': 5}, {'buses': 4}]


def solve(buses=3, students=9):
    return float(Fraction(buses - 1, buses) ** students)


def check(buses=3, students=9):
    empty, used = 1, 0      # ways with the first bus empty so far, and not empty
    for _ in range(students):
        empty, used = empty * (buses - 1), used * buses + empty
    return empty / (empty + used)
