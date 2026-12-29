"""ข้อ 26 — ω = −(1 + i)/√2 has argument 5π/4, so z = 2 cis(3π/2) = −2i.

``check`` multiplies ω by 2(cos 45° + i sin 45°)."""
from math import sqrt

PARAMS = {'size': 2}
ANSWER = '-3 - 2i'
VARIANTS = [{'size': 1}, {'size': 3}]


def _show(z):
    return f'{round(z.real, 6) + 0.0:g} {"-" if z.imag < 0 else "+"} {abs(round(z.imag, 6)):g}i'


def solve(size=2):
    return _show(complex(1 - size * size, -size))


def check(size=2):
    c = -sqrt(0.5)
    w = complex(c, c)
    z = w * (1 + 1j) / sqrt(2) * size / abs(w) ** 2
    assert abs(abs(w * z) - size) < 1e-9
    return _show(z * z + z + 1)
