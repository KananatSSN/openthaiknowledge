"""ข้อ 10 — 1/(cos 1 + i sin 1) = cos 1 − i sin 1, so set 4 is closed under inverses; in set 2 the last two are equal.

``check`` inverts every member of each set."""
from math import cos, pi, sin

PARAMS = {'t': 1}
ANSWER = '4'
VARIANTS = [{'t': pi}]


def solve(t=1):
    return '2, 4' if abs(sin(t)) < 1e-9 else '4'


def check(t=1):
    w = complex(cos(t), sin(t))
    S = ((1, 1 - 1j, 1 + 1j), (1, w, 1 / w.conjugate()), (1, 1 - 1j, 1 / (1 + 1j)), (1, w, w.conjugate()))
    return ', '.join(str(i) for i, s in enumerate(S, 1) if all(any(abs(1 / z - u) < 1e-9 for u in s) for z in s))
