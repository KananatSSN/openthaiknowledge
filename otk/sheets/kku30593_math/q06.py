"""ข้อ 6 — 2 °C per 50 m from 28 °C: y = 0.04x + 28.

The answer is (slope, intercept). ``check`` reads two depths."""

PARAMS = {'rise': 2, 'per': 50, 'top': 28}
ANSWER = (0.04, 28)
VARIANTS = [{'per': 100}, {'rise': 3}, {'top': 30, 'per': 25}]


def solve(rise=2, per=50, top=28):
    return (rise / per, top)


def check(rise=2, per=50, top=28):
    t = lambda x: top + rise * x / per
    return (round(t(1000) - t(0), 12) / 1000, t(0))
