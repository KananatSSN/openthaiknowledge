"""ข้อ 32 — Even n each give √2/2 and odd n each give −(√2/2)i: (√2/2)(21 − 20i).

``check`` adds the terms."""
from math import cos, pi, sqrt

PARAMS = {'top': 40}
ANSWER = '(√2/2)(21 − 20i)'
VARIANTS = [{'top': 30}]


def solve(top=40):
    return f'(√2/2)({top // 2 + 1} − {(top + 1) // 2}i)'


def check(top=40):
    total, unit = 0, 1
    for n in range(top + 1):
        total += unit * cos((45 + 90 * n) * pi / 180)
        unit *= 1j
    total /= sqrt(2) / 2
    a, b = round(total.real), round(-total.imag)
    assert abs(total - complex(a, -b)) < 1e-9
    return f'(√2/2)({a} − {b}i)'
