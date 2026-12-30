"""ข้อ 4 — Mathematics 40, English 24, science 42 of 50: 84 %.

``check`` tries the marks in science; m is the 40."""
PARAMS = {'m': 40}
ANSWER = 84
VARIANTS = [{'m': 20}]


def solve(m=40):
    return m * 3 * 7 * 2 / (5 * 4)


def check(m=40):
    e = next(k for k in range(51) if 5 * k == 3 * m)
    return next(100 * s / 50 for s in range(51) if 4 * s == 7 * e)

