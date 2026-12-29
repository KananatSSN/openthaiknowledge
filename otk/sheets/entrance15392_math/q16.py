"""ข้อ 16 — (√(2s² + s) − 1)² = 0 gives s = 1/2 or −1: x = π/6, 5π/6, 3π/2.

``check`` tests multiples of π/12 in the equation."""
from math import pi, sin, sqrt

PARAMS = {'b': 1}                               # 2s² + 1 = −bs + 2√(2s² + bs)
ANSWER = '4'
VARIANTS = [{'b': -1}]


def _pick(k):                                   # k: multiples of π/12
    opts = (lambda j: j <= 12, lambda j: 6 <= j <= 18, lambda j: j >= 12, lambda j: j <= 12 or j >= 18)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(o(j) for j in k)) or 'ไม่มี'


def solve(b=1):
    return _pick((2, 10, 18) if b == 1 else (6, 14, 22))


def check(b=1):
    k = []
    for j in range(25):
        s = sin(j * pi / 12)
        r = 2 * s * s + b * s
        if r > -1e-12 and abs(r + 1 - 2 * sqrt(max(r, 0))) < 1e-12:
            k.append(j)
    return _pick(k)
