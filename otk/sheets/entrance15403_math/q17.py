"""ข้อ 17 — 4x = −4 at T(−1, 3); the normal has slope ¼: 4y − x = 13.

``check`` finds T by a double root and tests the options."""
PARAMS = {'m': -4}                              # the slope of the tangent
ANSWER = '2'
VARIANTS = [{'m': 4}]
_O = ((1, 4, 11), (-1, 4, 13), (-4, 1, 7), (4, 1, -1))         # ax + by = c


def solve(m=-4):
    x = m / 4
    y = 2 * x * x + 1
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if a * x + b * y == c and -a / b == -1 / m) or '5'


def check(m=-4):
    T = next((x, 2 * x * x + 1) for x in (k / 8 for k in range(-80, 81))
             if all(2 * u * u + 1 >= 2 * x * x + 1 + m * (u - x) for u in (x - 0.5, x - 0.01, x + 0.01, x + 0.5)))
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if a * T[0] + b * T[1] == c and a * m == b) or '5'
