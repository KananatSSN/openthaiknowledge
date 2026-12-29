"""ข้อ 35 — s = 3 and the mean is 53 − 3 = 50.

``check`` tries whole means."""
PARAMS = {'var': 9, 'x': 53, 'z': 1}
ANSWER = 0.06
VARIANTS = [{'z': 2, 'x': 46}, {'var': 16, 'x': 54}]


def solve(var=9, x=53, z=1):
    s = var ** 0.5
    return round(s / (x - z * s), 2)


def check(var=9, x=53, z=1):
    m = next(m for m in range(1, 100) if (x - m) ** 2 == z * z * var and x > m)
    return round(((x - m) / z) / m, 2)
