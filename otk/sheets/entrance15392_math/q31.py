"""ข้อ 31 — The line is 2x + 3y = 0, which holds (0, 0), (3, −2) and (6, −4).

``check`` asks whether each point is a multiple of (−3, 2)."""
PARAMS = {'a': (2, 3)}
ANSWER = '1'
VARIANTS = [{'a': (3, 2)}, {'a': (-3, 2)}]
_O = (((0, 0), (3, -2), (6, -4)), ((-4, 1), (-1, -1), (2, -3)), ((-4, -6), (-2, -3), (0, 0)), ((-2, 3), (0, 0), (2, -3)))


def solve(a=(2, 3)):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(a[0] * x + a[1] * y == 0 for x, y in o))


def check(a=(2, 3)):
    line = {(-a[1] * k / 6, a[0] * k / 6) for k in range(-60, 61)}
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(any(abs(x - u) + abs(y - v) < 1e-9 for u, v in line) for x, y in o))
