"""ข้อ 11 — (y − 2)² = 4(x + 3) has focus (−2, 2); the line has slope 4/3.

``check`` finds the focus as the point where the half chord is twice the distance from the vertex."""
PARAMS = {'c': 8}                               # y² − 4y − 4x = c
ANSWER = '2'
VARIANTS = [{'c': -60}]
_O = ((3, -4, 21), (4, -3, 14), (7, 2, -19), (2, 7, -44))


def _pick(f):
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if a + 6 * b + c == 0 and a * f + 2 * b + c == 0) or 'ไม่มี'


def solve(c=8):
    return _pick(1 - (c + 4) / 4)


def check(c=8):
    xs = [k / 8 for k in range(-400, 400) if c + 4 + k / 2 >= 0]
    v = min(xs)
    return _pick(next(x for x in xs if x > v and (c + 4 + 4 * x) ** 0.5 == 2 * (x - v)))
