"""ข้อ 1 — 2 + 6 + 12 = 20 and 50% of 60 is 30: the difference is 10.

``check`` works in hundredths; last is the 60."""
PARAMS = {'last': 60}
ANSWER = 10
VARIANTS = [{'last': 100}]


def solve(last=60):
    return abs(0.1 * 20 + 0.2 * 30 + 0.3 * 40 - 0.5 * last)


def check(last=60):
    return abs(10 * 20 + 20 * 30 + 30 * 40 - 50 * last) / 100

