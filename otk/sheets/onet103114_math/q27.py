"""ข้อ 27 — P₃ = 0.6, so the mean is 0.15·74 + 0.25·80 + 0.6·62 = 68.3.

``check`` lists 100 marks in these shares."""
from fractions import Fraction

PARAMS = {'marks': (74, 80, 62), 'percent': (15, 25)}
ANSWER = 68.3
VARIANTS = [{'marks': (60, 70, 85)}, {'percent': (20, 30)}, {'marks': (90, 50, 71), 'percent': (10, 40)}]


def solve(marks=(74, 80, 62), percent=(15, 25)):
    a, b = percent
    return Fraction(a * marks[0] + b * marks[1] + (100 - a - b) * marks[2], 100)


def check(marks=(74, 80, 62), percent=(15, 25)):
    a, b = percent
    listed = [marks[0]] * a + [marks[1]] * b
    listed += [marks[2]] * (100 - len(listed))
    return Fraction(sum(listed), len(listed))
