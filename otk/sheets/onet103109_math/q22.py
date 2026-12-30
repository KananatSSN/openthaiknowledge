"""ข้อ 22 — 8y = 8 gives y = 1 and x = −2, so x − 2y = −4. The answer is the option number.

``check`` searches the whole numbers; c is the −8."""
PARAMS = {'c': -8}
ANSWER = 2
VARIANTS = [{'c': -12}]


def solve(c=-8):
    y = -c / 8
    x = -2 * y
    return next((k for k, (u, v) in enumerate(((x + 2 * y, -3), (x - 2 * y, -4), (2 * x + y, 3), (2 * x - y, 5)), 1) if abs(u - v) < 1e-9), None)


def check(c=-8):
    found = [(x / 2, y / 2) for x in range(-20, 21) for y in range(-20, 21) if 3 * x + 6 * y == 0 and 3 * x - 2 * y == 2 * c]
    x, y = found[0]
    ok = (x + 2 * y == -3, x - 2 * y == -4, 2 * x + y == 3, 2 * x - y == 5)
    return next((k for k, v in enumerate(ok, 1) if v), None)

