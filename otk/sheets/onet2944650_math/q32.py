"""ข้อ 32 — After the first student 2 of the remaining 5 have the same sex.

``check`` lists the ordered pairs."""
from fractions import Fraction

PARAMS = {'schools': 3}
ANSWER = '2/5'
VARIANTS = [{'schools': 4}]


def solve(schools=3):
    return str(Fraction(schools - 1, 2 * schools - 1))


def check(schools=3):
    people = [(s, x) for s in range(schools) for x in 'MF']
    pairs = [(p, q) for p in people for q in people if p != q]
    return str(Fraction(sum(p[1] == q[1] for p, q in pairs), len(pairs)))
