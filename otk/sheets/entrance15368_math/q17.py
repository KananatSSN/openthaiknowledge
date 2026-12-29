"""ข้อ 17 — 1/z̄₂ = 2z₁ − 1 = √3 i, so 1/z₂ = −√3 i.

``check`` solves for z₂ and divides."""
from math import cos, pi, sin

PARAMS = {'n': 6}
ANSWER = '0, -1.732051'                         # real and imaginary part
VARIANTS = [{'n': 9}, {'n': 12}]


def solve(n=6):
    t = n * pi / 18
    return f'{round(2 * cos(t) - 1, 6) + 0:g}, {round(-2 * sin(t), 6) + 0:.7g}'


def check(n=6):
    z1, w = 1, complex(cos(pi / 18), sin(pi / 18))
    for _ in range(n):
        z1 *= w
    conj = 1 / (2 * z1 - 1)
    assert abs(2 * z1 * conj - 1 - conj) < 1e-9
    v = 1 / conj.conjugate()
    return f'{round(v.real, 6) + 0:g}, {round(v.imag, 6) + 0:.7g}'
