"""ข้อ 8 — Six lines are 12 children, one line is 2.

``check`` tries the scale; b lists the bars."""
PARAMS = {'b': (4, 6, 8, 3)}
ANSWER = 16
VARIANTS = [{'b': (5, 4, 7, 3)}]


def solve(b=(4, 6, 8, 3)):
    return 12 // b[1] * b[2]


def check(b=(4, 6, 8, 3)):
    scale = next(v for v in range(1, 13) if sum([v] * b[1]) == 12)
    return sum([scale] * b[2])

