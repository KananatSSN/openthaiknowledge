"""ข้อ 13 — z₁ − z₂ real gives b = d, then z₁² + z₂² real gives ab + cd = b(a + c) = 0, c = −a. So |z₁| = |z₂| and
z₁z₂ = −(a² + b²) is real: both are right.

The conditions are that z₁² + σz₂² and z₁ + τz₂ are real, σ = 1 and τ = −1 as printed. ``check`` tries small whole
numbers."""
from itertools import product

PARAMS = {'sigma': 1, 'tau': -1}
ANSWER = 'กข'
VARIANTS = [{'tau': 1}, {'sigma': -1}, {'sigma': -1, 'tau': 1}]


def solve(sigma, tau):
    # d = −τb and c = στa, so the lengths agree and Im(z₁z₂) = ad + bc = τab(σ − 1)
    return 'ก' + ('ข' if sigma == 1 else '')


def check(sigma, tau):
    values = [v for v in range(-4, 5) if v]
    ok = [True, True]
    for a, b, c, d in product(values, repeat=4):
        z, w = complex(a, b), complex(c, d)
        if (z * z + sigma * w * w).imag == 0 == (z + tau * w).imag:
            ok[0] &= a * a + b * b == c * c + d * d
            ok[1] &= (z * w).imag == 0
    return ''.join(n for n, t in zip('กข', ok) if t) or 'ไม่มี'
