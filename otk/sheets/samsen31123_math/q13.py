"""ข้อ 13 — with sides cut in fifths, a unit strip of the picture has base unit u and height h; the shaded trapezoid (1 and 2 units
wide) is 1.5uh = 12, so uh = 8 and the triangle ½·5u·5h = 100.

The answer is the triangle's area. The shaded piece is read from the picture as the transcript describes it. ``check`` builds the
triangle and cuts the trapezoid in coordinates."""

from fractions import Fraction

PARAMS = {'shaded': 12, 'n': 5, 'top': 1, 'bot': 2}
ANSWER = 100
VARIANTS = [{'shaded': 15}, {'n': 6}, {'top': 2, 'bot': 3}]
NOTE = 'The shaded trapezoid is read from the picture as the transcript describes it.'


def solve(shaded=12, n=5, top=1, bot=2):
    uh = Fraction(2 * shaded, top + bot)
    v = Fraction(n * n, 2) * uh
    return int(v) if v.denominator == 1 else float(v)


def check(shaded=12, n=5, top=1, bot=2):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    u, h = 1.0, 1.0
    tri = shoe([(0.0, 0.0), (n * u, 0.0), (n * u / 2, n * h)])
    trap = shoe([(0.0, 0.0), (bot * u, 0.0), (bot * u - u / 2, h), (bot * u - u / 2 - top * u, h)])
    v = shaded * tri / trap
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
