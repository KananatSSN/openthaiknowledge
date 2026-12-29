"""ข้อ 25 — f′ = 8x^(1/3) + x^(−2/3) is 0 at −1/8 and changes from − to +: least value 3/8 − 3/2 = −9/8.

``check`` compares values just beside each point."""
PARAMS = {'b': 3}                               # 6x^(4/3) + b·x^(1/3)
ANSWER = '3'
VARIANTS = [{'b': -3}]


def solve(b=3):
    x = -b / 24
    return '3' if x == -1 / 8 else 'ไม่มี'


def check(b=3):
    def f(x):
        r = abs(x) ** (1 / 3) * (1 if x >= 0 else -1)
        return 6 * r ** 4 + b * r
    ok = []
    for i, (x, v, s) in enumerate(((0, 0, 1), (0, 0, -1), (-1 / 8, -9 / 8, 1), (-1 / 8, -9 / 8, -1)), 1):
        if abs(f(x) - v) < 1e-9 and all(s * (f(x + h) - f(x)) > 0 for h in (-1e-3, -1e-2, 1e-3, 1e-2)):
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
