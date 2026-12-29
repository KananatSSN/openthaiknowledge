"""ข้อ 26 — sec x + tan x = (1 + sin x)/cos x = tan(x/2 + π/4). In 3 and 4 the signs are exchanged, and 1 is cot(x/2).

``check`` tests several x."""
from math import cos, pi, sin, tan

PARAMS = {'s': -1}                              # 3: (1 + s·cos x)/2, 4: (1 − s·cos x)/2
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s == -1 else '2, 3, 4'


def check(s=-1):
    X = (0.3, 1.1, 2, 4, 5.5)
    t = (lambda x: 1 / sin(x) + cos(x) / sin(x) - tan(x / 2), lambda x: 1 / cos(x) + tan(x) - tan(x / 2 + pi / 4),
         lambda x: cos(x / 2) ** 2 - (1 + s * cos(x)) / 2, lambda x: sin(x / 2) ** 2 - (1 - s * cos(x)) / 2)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if all(abs(f(x)) < 1e-9 for x in X))
