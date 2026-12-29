"""ข้อ 14 — R(−3/2, 15/2), S(−3/2, 4), slope 3/11: 22y − 6x − 97 = 0.

``check`` takes a second point of the line and tests both."""
PARAMS = {'y0': 4}
ANSWER = -97
VARIANTS = [{'y0': 3}]


def solve(y0=4):
    return -(22 * y0 + 9)


def check(y0=4):
    x = (-7 + 4) / 2
    c = {-(22 * y - 6 * u) for u, y in ((x, y0), (x + 4 + 7, y0 + 9 - 6))}
    return c.pop() if len(c) == 1 else None
