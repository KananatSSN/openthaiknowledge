"""ข้อ 17 — through (5, 3) with slope 10/27.

``check`` tests that each line meets the curve and leaves it slowly."""
PARAMS = {'x0': 5}
ANSWER = '1'
VARIANTS = [{'x0': -5}]
_O = ((10, -27, 31), (5, -13, 14), (27, -10, -105), (13, -5, -50))


def solve(x0=5):
    y = 3                                       # the cube root of 27 at ±5
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if a * x0 + b * y + c == 0 and 27 * a == -b * 2 * x0) or 'ไม่มี'


def check(x0=5):
    out = []
    for i, (a, b, c) in enumerate(_O, 1):
        gap = [abs(((x0 + h) ** 2 + 2) ** (1 / 3) + (a * (x0 + h) + c) / b) for h in (0, 1e-4, -1e-4)]
        if gap[0] < 1e-9 and max(gap) < 1e-7:
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
