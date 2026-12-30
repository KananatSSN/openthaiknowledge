"""ข้อ 7 — The box is 4 times the size of a wide and 4.5 high: 18.

``check`` tries the values; s is the 18."""
PARAMS = {'s': 18}
ANSWER = 1
VARIANTS = [{'s': 36}]


def solve(s=18):
    return s / 18


def check(s=18):
    return next(k / 10 for k in range(1, 1000) if abs(abs(3 * k / 10 + k / 10) * (5 / 2 + 2) - s) < 1e-9)

