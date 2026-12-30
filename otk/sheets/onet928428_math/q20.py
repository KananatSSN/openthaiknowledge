"""ข้อ 20 — The father is 45, which is 30 years less than 75.

``check`` tries the ages; g is the 75."""
PARAMS = {'g': 75}
ANSWER = 30
VARIANTS = [{'g': 80}]


def solve(g=75):
    return g * 2 // 5


def check(g=75):
    return next(g - f for f in range(1, g) if 5 * f == 3 * g)

