"""ข้อ 29 — 45 + 20 = 65 of the 150 students: 13/30.

``check`` lists the students."""
from fractions import Fraction

TABLE = ((45, 25), (20, 20), (25, 15))
PARAMS = {'level': 0, 'rows': (0, 1)}
ANSWER = Fraction(13, 30)
VARIANTS = [{'level': 1}, {'rows': (1, 2)}, {'level': 1, 'rows': (2,)}]


def solve(level=0, rows=(0, 1)):
    return Fraction(sum(TABLE[r][level] for r in rows), sum(map(sum, TABLE)))


def check(level=0, rows=(0, 1)):
    people = [(r, k) for r, row in enumerate(TABLE) for k, n in enumerate(row) for _ in range(n)]
    return Fraction(sum(k == level and r in rows for r, k in people), len(people))
