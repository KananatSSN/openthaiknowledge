"""ข้อ 28 — aᵢᵢ = −aᵢᵢ makes the diagonal 0; (det A)² = det B ≠ 0 makes A nonsingular.

``check`` tests small whole-number matrices."""
from itertools import product

PARAMS = {'s': -1}                              # A = s·Aᵗ
ANSWER = '(1), (2)'
VARIANTS = [{'s': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(s=-1):
    return _label(s == -1, True)


def check(s=-1):
    M = list(product(range(-2, 3), repeat=4))

    def det(m):
        return m[0] * m[3] - m[1] * m[2]
    one = all(a == d == 0 for a, b, c, d in M if (a, b, c, d) == (s * a, s * c, s * b, s * d))
    two = all(det((a, b, c, d)) != 0 for a, b, c, d in M
              if det((a * a + b * c, a * b + b * d, c * a + d * c, c * b + d * d)) != 0)
    return _label(one, two)
