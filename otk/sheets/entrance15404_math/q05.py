"""ข้อ 5 — 2 cot 2A tan A = 1 − tan² A, not sec² A = 1 + tan² A. The others are identities.

``check`` puts angles in."""
from math import cos, pi, sin, tan

PARAMS = {'s': 1}                               # 1 + s·tan² A on the left of 5
ANSWER = '5'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '5' if s == 1 else 'ไม่มี'


def check(s=1):
    X = (0.2, 0.6, 1.3)

    def d(x):
        return x * pi / 180
    t = (all(abs((sin(a) - cos(a)) / (sin(a) + cos(a)) - tan(2 * a) + 1 / cos(2 * a)) < 1e-9 for a in X),
         abs(sin(pi / 14) * sin(3 * pi / 14) * sin(5 * pi / 14) - 1 / 8) < 1e-9, all(abs(sin(a) - 2 * sin(a / 2) * cos(a / 2)) < 1e-9 for a in X),
         abs(1 / tan(d(15)) + 1 / tan(d(75)) + 1 / tan(d(135)) - 3) < 1e-9,
         all(abs(1 + s * tan(a) ** 2 - 2 / tan(2 * a) * tan(a)) < 1e-9 for a in X))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
