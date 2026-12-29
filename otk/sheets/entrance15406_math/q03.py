"""ข้อ 3 — sin² θ = 5/4 is impossible. As printed 3 is impossible as well: −1 + 2 + √2/2 is not 1 + (√2/2)(√3/2). (The key has 5; the last fraction of 3, copied from item 1, does not belong there.)
a² + b² ≥ 2ab makes 2 possible, and in 4 the value is 1.5 + 3 − 0.8.

``check`` works the statements out."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'stray': True}                        # with the stray fraction in 3
ANSWER = '3, 5'
VARIANTS = [{'stray': False}]


def solve(stray=True):
    return '3, 5' if stray else '5'


def check(stray=True):
    left = 1 / tan(23 * pi / 4) + 1 / cos(7 * pi / 3) - sin(15 * pi / 4)
    right = tan(pi / 4) + cos(7 * pi / 4) * (2 * cos(5 * pi / 3) * sin(7 * pi / 3) if stray else 1)
    A = pi + 0.9272952180016122                 # 180° + tan⁻¹(4/3)
    four = abs(3 * tan(A) - 4) < 1e-9 and 2 / tan(A) - 5 * cos(A) + sin(A) > 0
    t = (abs(1 / 2.375) <= 1, all(abs(2 * a * b / (a * a + b * b)) <= 1 for a in (1, 2, -5) for b in (1, 3)), abs(left - right) < 1e-9, four, sqrt(5 / 4) <= 1)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
