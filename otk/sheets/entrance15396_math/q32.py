"""ข้อ 32 — (n − 1)/n → 1 with a changing sign never settles; the others tend to 1, 0 and 0.

``check`` compares neighbouring terms far out."""
from math import cos, sin

PARAMS = {'signs': True}                        # the factor (−1)^(n + 1) in option 3
ANSWER = '3'
VARIANTS = [{'signs': False}]


def solve(signs=True):
    return '3' if signs else 'ไม่มี'


def check(signs=True):
    seqs = (lambda n: sin(1 / n) ** 2 + cos(1 / n) ** 2, lambda n: (-1) ** (n + 1) / (2 * n - 1),
            lambda n: ((-1) ** (n + 1) if signs else 1) * (n - 1) / n, lambda n: (-0.5) ** n)
    N = 10 ** 6
    return ', '.join(str(i) for i, a in enumerate(seqs, 1) if max(abs(a(N + k) - a(N)) for k in range(1, 9)) > 1e-3) or 'ไม่มี'
