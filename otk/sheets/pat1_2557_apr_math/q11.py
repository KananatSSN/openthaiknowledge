"""ข้อ 11 — a² − b² = 4R²(sin² 2B − sin² B) = 4R² sin 3B sin B = cb, since sin 3B = sin C: a² = b² + bc, choice 3.

``big`` is the angle that is twice ``small``. The answer lists the choices that hold. ``check`` builds triangles from
coordinates."""
import math

PARAMS = {'big': 'A', 'small': 'B'}
ANSWER = (3,)
VARIANTS = [{'big': 'C'}, {'big': 'C', 'small': 'A'}, {'small': 'C'}]


def solve(big, small):
    # (side of big)² = (side of small)² + (side of small)(third side)
    third = ({'A', 'B', 'C'} - {big, small}).pop()
    rule = (big, small, frozenset((small, third)))
    choices = (('C', 'A', frozenset('AB')), ('C', 'B', frozenset('AB')), ('A', 'B', frozenset('BC')), ('A', 'C', frozenset('BC')))
    return tuple(i for i, c in enumerate(choices, 1) if c == rule)


def check(big, small):
    good = [True] * 4
    for deg in (13, 25, 37, 50):
        angle = {small: math.radians(deg), big: math.radians(2 * deg)}
        third = ({'A', 'B', 'C'} - {big, small}).pop()
        # the base of length 1 lies between the two known angles
        t, u = angle[small], angle[big]
        x = math.tan(u) / (math.tan(t) + math.tan(u)) if abs(math.cos(u)) > 1e-12 else 1.0
        h = x * math.tan(t)
        side = {third: 1.0, big: math.hypot(x, h), small: math.hypot(1 - x, h)}
        a, b, c = side['A'], side['B'], side['C']
        pairs = ((c * c, a * a + a * b), (c * c, b * b + a * b), (a * a, b * b + b * c), (a * a, c * c + b * c))
        good = [g and abs(p - q) < 1e-9 for g, (p, q) in zip(good, pairs)]
    return tuple(i for i, g in enumerate(good, 1) if g)
