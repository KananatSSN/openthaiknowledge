"""ข้อ 3 — sin(180° − 38°) = sin 38°.

``check`` compares the options in value; d is the angle."""
from math import cos, radians, sin

PARAMS = {'d': 38}
ANSWER = 'sin 142°'
VARIANTS = [{'d': 52}]


def solve(d=38):
    # d = 52: sin 52° = cos 38° as well
    return {38: 'sin 142°', 52: 'sin 52°, cos 38°'}[d]


def check(d=38):
    options = [('sin', 142), ('sin', 52), ('cos', 142), ('sin', 218), ('cos', 38)]
    return ', '.join(f'{f} {t}°' for f, t in options if abs((sin if f == 'sin' else cos)(radians(t)) - sin(radians(d))) < 1e-12)
