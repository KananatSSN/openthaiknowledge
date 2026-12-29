"""ข้อ 25 — 125 + 95 = 220 of the 900 students are in the sports club but not in ม. 4: 11/45.

``check`` lists the students."""
from fractions import Fraction

TABLE = ((85, 95, 120), (125, 75, 100), (95, 100, 105))
PARAMS = {'club': 0, 'not_level': 0}
ANSWER = Fraction(11, 45)
VARIANTS = [{'club': 1}, {'not_level': 2}, {'club': 2, 'not_level': 1}]


def solve(club=0, not_level=0):
    column = sum(row[club] for row in TABLE)
    return Fraction(column - TABLE[not_level][club], sum(map(sum, TABLE)))


def check(club=0, not_level=0):
    students = [(level, c) for level, row in enumerate(TABLE) for c, n in enumerate(row) for _ in range(n)]
    assert [sum(c == k for _, c in students) for k in range(3)] == [305, 270, 325]        # the printed totals
    return Fraction(sum(c == club and level != not_level for level, c in students), len(students))
