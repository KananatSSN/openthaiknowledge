"""ข้อ 123 — With sin C = cos A = c/b: cos BAM = 2c/√(a² + 4c²) = (sin C + cos A)/√(1 + sin²C + 2 sin C cos A).

``check`` measures several triangles and tests the options; v = 'C' asks for angle BCN with N the midpoint of AB."""
from math import acos, atan2, cos, hypot, sin, sqrt

PARAMS = {'v': 'A'}
ANSWER = '4'
VARIANTS = [{'v': 'C'}]


def solve(v='A'):
    # the figure is symmetric in A and C
    return '4' if v == 'A' else '2'


def check(v='A'):
    good = set('1234')
    for c, a in ((1, 1), (3, 4), (5, 2), (1, 7)):
        A, C = atan2(a, c), atan2(c, a)
        far, near = (a, c) if v == 'A' else (c, a)
        b, m = hypot(near, far), hypot(near, far / 2)
        # law of cosines in the half that touches B
        value = cos(acos((near * near + m * m - far * far / 4) / (2 * near * m)))
        assert b > m
        p, q = sin(A) + cos(C), sin(C) + cos(A)
        options = {'1': p / sqrt(1 + sin(A) ** 2 - 2 * sin(A) * cos(C)), '2': p / sqrt(1 + sin(A) ** 2 + 2 * sin(A) * cos(C)),
                   '3': q / sqrt(1 + sin(C) ** 2 - 2 * sin(C) * cos(A)), '4': q / sqrt(1 + sin(C) ** 2 + 2 * sin(C) * cos(A))}
        good = {k for k in good if abs(options[k] - value) < 1e-9}
    return ', '.join(sorted(good))
