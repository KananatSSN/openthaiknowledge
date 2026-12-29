"""ข้อ 29 — 2/3, 5/6, 3/4, 6/7 and 4/5: bag 4.

``check`` compares by cross-multiplying."""
PARAMS = {'orange4': 66}
ANSWER = 4
VARIANTS = [{'orange4': 55}]


def solve(orange4=66):
    p = [50 / 75, 55 / 66, 60 / 80, orange4 / 77, 80 / 100]
    return p.index(max(p)) + 1


def check(orange4=66):
    bags = ((50, 75), (55, 66), (60, 80), (orange4, 77), (80, 100))
    return next(i for i, (a, b) in enumerate(bags, 1) if all(a * d >= c * b for c, d in bags))
