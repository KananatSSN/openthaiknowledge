"""ข้อ 17 — A² + B² = 2 cos 2x vanishes at π/4 and 3π/4; A² − B² = 2i sin 2x also at π/2.

``check`` tests multiples of π/12."""
from math import cos, pi, sin

PARAMS = {'top': 12}                            # 0 ≤ x ≤ top·π/12
ANSWER = '(1)'
VARIANTS = [{'top': 4}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(top=12):
    return _label(True, top < 6)


def check(top=12):
    def zeros(s):
        r = set()
        for k in range(top + 1):
            a = complex(cos(k * pi / 12), sin(k * pi / 12))
            if abs(a * a + s / (a * a)) < 1e-9:
                r.add(k)
        return r
    return _label(zeros(1) == {k for k in (3, 9) if k <= top}, zeros(-1) == {k for k in (0, 12) if k <= top})
