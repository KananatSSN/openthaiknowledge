"""ข้อ 17 — A(4, 0), M has slope −4, so L is y = (x − 4)/4, which cuts the Y axis at −1.

``check`` finds L from right angles."""
PARAMS = {'c': 8}                               # N: 2x + 3y = c
ANSWER = '4'
VARIANTS = [{'c': -8}]


def solve(c=8):
    a = c / 2
    t = (a == -4, 1 / 4 < -4, False, -a / 4 == -1)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def check(c=8):
    a = next(x / 2 for x in range(-50, 51) if 2 * (x / 2) == c)
    dx, dy = 2 - 1, -1 - 3                      # along M
    b = next(k / 4 for k in range(-400, 401) if (0 - a) * dx + (k / 4) * dy == 0)     # L cuts the Y axis at b
    slope = (b - 0) / (0 - a)
    t = (a == -4, slope < dy / dx, 0 + 4 * a - 7 == 0 and b - 7 == 0, b == -1)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
