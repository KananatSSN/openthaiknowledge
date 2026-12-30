"""ข้อ 8 — Turning (2, 2) by 90° gives (−2, 2). The answer is the option number.

``check`` moves the centre as a complex number; to is the image."""
PARAMS = {'to': (-2, 2)}
ANSWER = 3
VARIANTS = [{'to': (-2, -2)}]


def solve(to=(-2, 2)):
    x, y = 2, 2
    return [(x - 2, y), (x - 3, y), (-y, x), (-x, -y)].index(tuple(to)) + 1


def check(to=(-2, 2)):
    a = 2 + 2j
    return next(i for i, z in enumerate((a - 2, a - 3, a * 1j, a * 1j * 1j), 1) if z == complex(*to))

