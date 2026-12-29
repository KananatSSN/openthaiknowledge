"""ข้อ 16 — Through the midpoint (2, 5) with slope −3/2: 2y + 3x − 16 = 0.

``check`` takes two points of each option and compares their distances."""
PARAMS = {'y': 7}                               # the second point is (5, y)
ANSWER = '3'
VARIANTS = [{'y': 1}]
_O = ((3, 2, -8), (3, 2, -3), (3, 2, -16), (2, 3, -19))


def solve(y=7):
    dy = y - 3
    p = (3, dy / 2, -(6 + dy / 2 * (y + 3) / 2))          # 6x + (y₂ − 3)y = …, halved
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == p) or 'ไม่มี'


def check(y=7):
    def even(a, b, c, x):
        t = -(a * x + c) / b
        return abs((x + 1) ** 2 + (t - 3) ** 2 - (x - 5) ** 2 - (t - y) ** 2) < 1e-9
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if even(a, b, c, 0) and even(a, b, c, 7)) or 'ไม่มี'
