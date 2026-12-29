"""ข้อ 13 — P(−2, 4): the line is y = −2x and the circle x² + y² + 2x − 4y = 0.

``check`` tests the corners of the box on OP, which all lie on the circle."""
PARAMS = {'e': -8}                              # x² + 4x + y² + ey + 11 = 0
ANSWER = '4'
VARIANTS = [{'e': 8}]
_O = ((4, 2, -4, -10), (-4, 2, -2, 0), (2, 2, -4, -10), (-2, 2, -4, 0))


def solve(e=-8):
    p, q = -2, -e / 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (q / p, -p, -q, 0)) or 'ไม่มี'


def check(e=-8):
    p, q = -2, -e / 2
    out = []
    for i, (m, a, b, c) in enumerate(_O, 1):
        if q == m * p and all(x * x + a * x + y * y + b * y + c == 0 for x in (0, p) for y in (0, q)):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
