"""ข้อ 25 — a ∗ b says that b divides a. If z divides y and y divides x, z divides x + y: choice 1.

``rel`` names the relation: 'multiple' is the printed one. The answer lists the true choices. ``check`` tries small numbers."""
PARAMS = {'rel': 'multiple'}
ANSWER = (1,)
VARIANTS = [{'rel': 'divides'}, {'rel': 'equal'}, {'rel': 'at least'}]


def solve(rel):
    return {'multiple': (1,), 'divides': (2, 3), 'equal': (4,), 'at least': (1,)}[rel]


def check(rel):
    r = {'multiple': lambda a, b: a % b == 0, 'divides': lambda a, b: b % a == 0, 'equal': lambda a, b: a == b,
         'at least': lambda a, b: a >= b}[rel]
    good = [True] * 4
    R = range(1, 13)
    for x in R:
        for y in R:
            good[3] &= not r(x, y) or r(y, x)
            for z in R:
                good[0] &= not (r(x, y) and r(y, z)) or r(x + y, z)
                both = r(x, y) and r(x, z)
                good[1] &= not both or r(x, y * z)
                good[2] &= not both or r(x, y + z)
    return tuple(i for i, g in enumerate(good, 1) if g)
