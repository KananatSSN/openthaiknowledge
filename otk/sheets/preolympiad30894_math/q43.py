"""ข้อ 43 — P(−3) = 81 + 135 − 63 − 123 − 30 = 0, so x + 3 is a factor.

The answer lists the r in 1, 2, 3, 5 with x + r a factor; the x coefficient is ``m``.
``check`` divides synthetically."""

PARAMS = {'m': 41}
ANSWER = (3,)
VARIANTS = [{'m': -31}, {'m': -1}, {'m': 209}]


def solve(m=41):
    return tuple(r for r in (1, 2, 3, 5) if r ** 4 + 5 * r ** 3 - 7 * r * r - m * r - 30 == 0)


def check(m=41):
    out = []
    for r in (1, 2, 3, 5):
        value = 0
        for k in (1, -5, -7, m, -30):
            value = value * -r + k
        if value == 0:
            out.append(r)
    return tuple(out)
