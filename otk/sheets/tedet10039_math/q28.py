"""ข้อ 28 — 96 seconds are 4 round trips and 16 seconds: 12 cm from A. The answer is the option number.

``check`` moves the point second by second; o lists the marks of 3 cm."""
PARAMS = {'o': [2, 4, 5, 6, 8]}
ANSWER = 2
VARIANTS = [{'o': [4, 5, 6, 8, 2]}]


def solve(o=[2, 4, 5, 6, 8]):
    t = 96 % 20
    x = 3 * t if t <= 10 else 60 - 3 * t
    return o.index(x // 3) + 1


def check(o=[2, 4, 5, 6, 8]):
    x, way = 0, 3
    for _ in range(60 + 36):
        x += way
        if x in (0, 30):
            way = -way
    return next(k for k, m in enumerate(o, 1) if 3 * m == x)

