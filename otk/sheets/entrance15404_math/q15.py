"""ข้อ 15 — Q₃ − Q₁ = 48 and Q₃ + Q₁ = 48/0.2 = 240: 96 and 144.

``check`` tests the options."""
PARAMS = {'coef': 0.2}
ANSWER = '4'
VARIANTS = [{'coef': 0.4}]
_O = ((48, 72), (72, 48), (144, 96), (96, 144))


def solve(coef=0.2):
    s = 48 / coef
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o[0] - (s - 48) / 2) + abs(o[1] - (s + 48) / 2) < 1e-9) or '5'


def check(coef=0.2):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if (b - a) / 2 == 24 and abs((b - a) / (b + a) - coef) < 1e-9) or '5'
