"""ข้อ 8 — With t = tan θ: (1 + t)(1 − t²) = (1 + t)·2t², so t = −1 or t² = ⅓. The left side of 1 is (sin 2θ + 1)(2 cos 2θ − 1), with the same roots.

``check`` scans a full turn for the roots of each equation."""
from math import cos, radians, sin, tan

PARAMS = {'s': 1}                               # 1 − s·cos 2θ
ANSWER = '1'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '1' if s == 1 else 'ไม่มี'            # with 1 + cos 2θ: 1 − t² = 2


def check(s=1):
    def roots(f):                               # whole degrees, and any root strictly between two of them
        whole = {d for d in range(360) if d % 90 and abs(f(radians(d))) < 1e-9}
        return whole | {d + 0.5 for d in range(360) if f(radians(d + 0.01)) * f(radians(d + 0.99)) < 0}
    main = roots(lambda a: (1 - tan(a)) * (1 + sin(2 * a)) - (1 + tan(a)) * (1 - s * cos(2 * a)))
    F = (lambda a: sin(4 * a) + 2 * cos(2 * a) - sin(2 * a) - 1, lambda a: tan(a) / cos(a) + 1 / sin(2 * a), lambda a: 2 * cos(2 * a) - sin(a) - cos(a),
         lambda a: 2 * sin(a) ** 4 - 9 * sin(a) ** 2 + 4, lambda a: 2 * sin(a) - 5 + 2 / sin(a))
    return ', '.join(str(i) for i, f in enumerate(F, 1) if main and roots(f) == main) or 'ไม่มี'
