"""ข้อ 20 — The lowest and the highest mark add up to 201 − 65 = 136 and differ by 18: 59.

``check`` tries the marks; m is the 67."""
PARAMS = {'m': 67}
ANSWER = 59
VARIANTS = [{'m': 65}]


def solve(m=67):
    return (3 * m - 65 - 18) // 2


def check(m=67):
    return next(a for a in range(66) if (a + 65 + a + 18) / 3 == m)
