"""ข้อ 7 — the table is cumulative: 50–59 holds 185 − 145 = 40 of the 200 students, probability 0.2.

``idx`` picks the class. ``check`` lists every student with a class label and counts."""
from fractions import Fraction

PARAMS = {'cum': (10, 35, 80, 145, 185, 195, 200), 'idx': 4}
ANSWER = Fraction(1, 5)
VARIANTS = [{'idx': 0}, {'idx': 2}, {'idx': 6}]


def solve(cum=(10, 35, 80, 145, 185, 195, 200), idx=4):
    below = cum[idx - 1] if idx else 0
    return Fraction(cum[idx] - below, cum[-1])


def check(cum=(10, 35, 80, 145, 185, 195, 200), idx=4):
    students = []
    for k in range(len(cum)):
        while len(students) < cum[k]:
            students.append(k)
    return Fraction(students.count(idx), len(students))
