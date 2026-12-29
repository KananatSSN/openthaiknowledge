"""ข้อ 6 — A = (−1, −2/3) lies inside B = (−∞, −1/2] ∪ (3, ∞), so what is left is (−1/2, 3].

``check`` tests twelfths."""
from fractions import Fraction as F

PARAMS = {'strict': False}                      # (2x + 1)/(x − 3) ≥ 0, or > 0
ANSWER = '3'
VARIANTS = [{'strict': True}]


def solve(strict=False):
    return 'ไม่มี' if strict else '3'


def check(strict=False):
    def left(x):
        q = None if x == 3 else (2 * x + 1) / (x - 3)
        return not (3 * x * x + 5 * x + 2 < 0 or (q is not None and (q > 0 if strict else q >= 0)))
    h, t = F(-1, 2), F(-2, 3)
    opts = (lambda x: False, lambda x: -1 <= x < t, lambda x: h < x <= 3, lambda x: x <= -1 or t <= x < h or x >= 3)
    G = [F(k, 12) for k in range(-60, 61)]
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(left(x) == o(x) for x in G)) or 'ไม่มี'
