"""ข้อ 20 — Of the 60 people on the treadmill 20 come in the morning: 1/3.

``check`` lists the 200 members."""
from fractions import Fraction

PARAMS = {'row': 0, 'col': 0}
ANSWER = Fraction(1, 3)
VARIANTS = [{'row': 1}, {'col': 1}, {'row': 3, 'col': 2}]
TABLE = ((20, 30, 10), (10, 40, 30), (15, 20, 5), (5, 10, 5))


def solve(row=0, col=0):
    return Fraction(TABLE[row][col], sum(TABLE[row]))


def check(row=0, col=0):
    members = [(i, j) for i, r in enumerate(TABLE) for j, n in enumerate(r) for _ in range(n)]
    assert len(members) == 200
    group = [m for m in members if m[0] == row]
    return Fraction(sum(j == col for _, j in group), len(group))
