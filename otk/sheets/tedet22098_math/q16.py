"""ข้อ 16 — Each sheet has 98 cm²; the overlap is 196 − 160 = 36.

``check`` tries the side of the overlap; s is the area of the figure."""
PARAMS = {'s': 160}
ANSWER = 6
VARIANTS = [{'s': 171}]


def solve(s=160):
    return next(x for x in range(1, 10) if x * x == 196 - s)


def check(s=160):
    return next(x for x in range(1, 10) if 2 * (98 - x * x) + x * x == s)

