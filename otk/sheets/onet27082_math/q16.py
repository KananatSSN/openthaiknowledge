"""ข้อ 16 — 4 letters of 26 are in the name and 22 are not: 18/26 = 9/13.

``check`` counts all 130 pieces; name is the name."""
PARAMS = {'name': 'JANE'}
ANSWER = 0.6923076923076923
TOL = 1e-09
VARIANTS = [{'name': 'ANNA'}]


def solve(name='JANE'):
    k = len(set(name))
    return (26 - 2 * k) / 26


def check(name='JANE'):
    box = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' * 5
    yes = sum(c in name for c in box)
    return abs(yes - (len(box) - yes)) / len(box)

