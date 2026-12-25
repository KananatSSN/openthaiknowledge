"""ข้อ 35 — |z₁ + z₂|² + |z₁ − z₂|² = 36 gives |z₂| = 3, and 2(z₁z̄₂ + z̄₁z₂) = 9 − 27, so the bottom is 9: (33 − 15)/9 = 2.

``p`` and ``q`` are the 11 and 5, ``gap2`` is |z₁ − z₂|². ``check`` finds z₂ for z₁ = 3."""
import math

PARAMS = {'p': 11, 'q': 5, 'gap2': 27}
ANSWER = 2
VARIANTS = [{'p': 20}, {'gap2': 15}, {'q': 2, 'gap2': 36}]


def solve(p, q, gap2):
    size = math.sqrt((9 + gap2) / 2 - 9)
    return (3 * p - q * size) / abs((9 - gap2) / 2)


def check(p, q, gap2):
    # |3 + z| = 3 and |3 − z|² = gap2: subtracting gives the real part
    x = (9 - gap2) / 12
    z1, z2 = complex(3), complex(x, math.sqrt(9 - (3 + x) ** 2))
    assert abs(abs(z1 + z2) - 3) < 1e-9 and abs(abs(z1 - z2) ** 2 - gap2) < 1e-9
    return (abs(p * z1.conjugate()) - abs(q * z2)) / abs(z1 * z2.conjugate() + z1.conjugate() * z2)
