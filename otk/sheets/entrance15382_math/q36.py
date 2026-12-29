"""ข้อ 36 — the time at z = −1.5 is 15.6 − 2.16.

``check`` tries hundredths of a second."""
PARAMS = {'z': -1.5}
ANSWER = 13.44
VARIANTS = [{'z': -1.25}, {'z': 0.5}]


def solve(z=-1.5):
    return round(15.6 + z * 1.44, 9)


def check(z=-1.5):
    return next(k / 100 for k in range(0, 3000) if (k - 1560) * 100 >= z * 14400)
