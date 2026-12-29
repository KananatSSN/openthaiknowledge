"""ข้อ 26 — z = 32 cis 600° = 32 cis 240°, so its square roots are ±4√2 cis 120°.

``check`` multiplies out z and squares each option."""
from cmath import sqrt as csqrt
from math import sqrt

PARAMS = {'n': 5}
ANSWER = '4'
VARIANTS = [{'n': 7}, {'n': 4}]
_W = ((sqrt(3), 1), (1, sqrt(3)), (sqrt(3), -1), (1, -sqrt(3)))


def solve(n=5):
    # half of n · 120°, to a half turn; the options scaled to length 1
    turn = 60 * n % 180
    return ', '.join(str(i) for i, a in enumerate((30, 60, 150, 120), 1) if a == turn) or 'ไม่มี'


def check(n=5):
    root = csqrt((-1 + sqrt(3) * 1j) ** n)
    root /= abs(root)
    return ', '.join(str(i) for i, (p, q) in enumerate(_W, 1)
                     if min(abs(root - complex(p, q) / 2), abs(root + complex(p, q) / 2)) < 1e-9) or 'ไม่มี'
