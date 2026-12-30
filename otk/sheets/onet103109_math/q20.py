"""ข้อ 20 — 3 · (−1) − 1 = −4, not 2. The answer is the option number.

``check`` puts the point in; c is the −1 in option 3."""
PARAMS = {'c': -1}
ANSWER = 3
VARIANTS = [{'c': 5}]


def solve(c=-1):
    return 3 if 2 != -3 + c else None


def check(c=-1):
    x, y = -1, 2
    ok = (x == -1, y == 2, y == 3 * x + c, y == 3 * x + 5)
    return next((k for k, v in enumerate(ok, 1) if not v), None)

