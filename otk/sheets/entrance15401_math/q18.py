"""ข้อ 18 — r² = 1 + 1 = 2: x² + y² − 2x + 6y + 8 = 0.

``check`` tests the options: centre, point and the distance to the line."""
PARAMS = {'k': -3, 'c': 6}                      # the centre (1, k) and the line y − x + c = 0
ANSWER = '2'
VARIANTS = [{'k': 3, 'c': 0}]
_O = ((2, -6, 8), (-2, 6, 8), (-2, -6, 8), (-2, 6, 6), (-2, -6, 6))


def solve(k=-3, c=6):
    r2 = (k - 1 + c) ** 2 / 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (-2, -2 * k, 1 + k * k - r2)) or 'ไม่มี'


def check(k=-3, c=6):
    ok = []
    for i, (d, e, f) in enumerate(_O, 1):
        if (-d / 2, -e / 2) == (1, k):
            b = d + e - 2 * c                   # y = x − c in the circle: 2x² + bx + …
            q = c * c - e * c + f
            if b * b - 8 * q == 0 and -b / 4 == 2:
                ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
