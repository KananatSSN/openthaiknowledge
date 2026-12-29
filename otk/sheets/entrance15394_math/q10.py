"""ข้อ 10 — z₁ = p + bi, z₂ = a + bi: p² − b² − 2a² + 2b² = 0, so |z₁|² = p² + b² = 2a² = (2a)²/2.

``check`` makes such pairs and compares the options."""
from math import sqrt

PARAMS = {'diff': 'real'}                       # z₁ − z₂ real, or purely imaginary
ANSWER = '2'
VARIANTS = [{'diff': 'imaginary'}]


def solve(diff='real'):
    return '2' if diff == 'real' else 'ไม่มี'    # the other way |z₁|² = 2(Im z₂)²


def check(diff='real'):
    P = []
    for a, b in ((3, 1), (2, -2), (-5, 4)):
        if diff == 'real':
            P.append((complex(sqrt(2 * a * a - b * b), b), complex(a, b)))
        else:
            P.append((complex(b, sqrt(2 * a * a - b * b)), complex(b, a)))
    if any(abs((z * z - 2 * w * w).real) > 1e-9 for z, w in P):
        return None
    opts = (lambda w: 2 * (w + w.conjugate()) ** 2, lambda w: (w + w.conjugate()) ** 2 / 2,
            lambda w: 2 * w * w.conjugate(), lambda w: w * w.conjugate() / 2)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(o(w) - abs(z) ** 2) < 1e-9 for z, w in P)) or 'ไม่มี'
