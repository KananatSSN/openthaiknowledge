"""ข้อ 26 — z³ = cis 60°, so z¹⁸ = 1, z²⁷ = −1 and 1/(1 + i) = (1 − i)/2.

``check`` starts from a cube root and multiplies out."""
from math import cos, pi, sin

PARAMS = {'m': 6, 'low': 9}                     # z^(3m) over i − z^(3·low)
ANSWER = 0
VARIANTS = [{'m': 3}, {'m': 9, 'low': 3}]


def solve(m=6, low=9):
    top, bottom = cos(m * pi / 3) + 1j * sin(m * pi / 3), 1j - (cos(low * pi / 3) + 1j * sin(low * pi / 3))
    v = top * bottom.conjugate() / abs(bottom) ** 2
    return round(v.real + v.imag, 9)


def check(m=6, low=9):
    z = complex(cos(pi / 9 + 2 * pi / 3), sin(pi / 9 + 2 * pi / 3))     # another of the three cube roots
    assert abs(2 * z * z * z - complex(1, 3 ** 0.5)) < 1e-9
    top = bottom = 1
    for _ in range(3 * m):
        top *= z
    for _ in range(3 * low):
        bottom *= z
    v = top / (1j - bottom)
    return round(v.real + v.imag, 9)
