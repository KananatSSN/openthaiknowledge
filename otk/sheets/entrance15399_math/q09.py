"""ข้อ 9 — The vertex is (3, −3), the midpoint (1, −1) and r² = 8: x² + y² − 6x + 6y + 10 = 0.

``check`` tests the options: centre and point."""
PARAMS = {'y0': 1}                              # the line starts at (−1, y0)
ANSWER = '2'
VARIANTS = [{'y0': -9}]
_O = ((-6, 6, 26), (-6, 6, 10), (-6, 42, 316), (-6, 42, 566))


def solve(y0=1):
    x, y = 1, (y0 - 3) / 2
    f = 9 + 9 - (x - 3) ** 2 - (y + 3) ** 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (-6, 6, f)) or 'ไม่มี'


def check(y0=1):
    v = min((3 * x * x - 18 * x + 24, x) for x in (k / 4 for k in range(-40, 41)))[::-1]
    x, y = (v[0] - 1) / 2, (v[1] + y0) / 2
    return ', '.join(str(i) for i, (d, e, f) in enumerate(_O, 1) if (-d / 2, -e / 2) == v and x * x + y * y + d * x + e * y + f == 0) or 'ไม่มี'
