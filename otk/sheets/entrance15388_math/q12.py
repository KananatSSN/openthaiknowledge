"""ข้อ 12 — centre (3, −1), a = 3, c = 5 and b = 4, opening up and down.

``check`` measures the distances to the foci from points of each curve."""
from math import cos, hypot, tan

PARAMS = {'v': (2, -4)}                         # heights of the vertices
ANSWER = '4'
VARIANTS = [{'v': (3, -5)}]
_O = ((-1, 3, 16, 9), (1, -3, 16, 9), (1, -3, 9, 16), (-1, 3, 9, 16))


def solve(v=(2, -4)):
    k, a2 = (v[0] + v[1]) / 2, ((v[0] - v[1]) / 2) ** 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (k, 3, a2, (k + 6) ** 2 - a2))


def check(v=(2, -4)):
    top, out = v[0] + v[1] + 6, []              # the other focus
    for i, (k, h, a2, b2) in enumerate(_O, 1):
        pts = [(h + b2 ** 0.5 * tan(t), k + s * a2 ** 0.5 / cos(t)) for t in (0, 0.4, 1.1) for s in (1, -1)]
        if all(abs(abs(hypot(x - 3, y + 6) - hypot(x - 3, y - top)) - (v[0] - v[1])) < 1e-9 for x, y in pts):
            out.append(str(i))
    return ', '.join(out)
