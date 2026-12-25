"""ข้อ 4 — y² = 4/(1 + |1 − x|) runs over (0, 4], so A = [−2, 0) ∪ (0, 2]; B = [−1, 1]. A meets B, so ก is wrong; (A − B) and
(B − A) never meet, so ข is right.

4 is ``k``; g is √(s(m − x⁴)) with s = ±1. ``check`` tests a grid of real numbers."""
import math

PARAMS = {'k': 4, 's': 1, 'm': 1}
ANSWER = 'ข'
VARIANTS = [{'s': -1, 'm': 81}, {'s': -1}, {'k': 9, 's': -1, 'm': 100}]


def solve(k, s, m):
    # with s = 1 both sets hold small numbers; with s = −1, B is |x| ≥ m^(1/4)
    return ('ก' if s == -1 and k * k < m else '') + 'ข'


def check(k, s, m):
    grid = [j / 20 for j in range(-200, 201)]

    def in_a(y):                                         # is there an x with y²(1 + |1 − x|) = k?
        return y != 0 and k / (y * y) - 1 >= -1e-12
    A = {y for y in grid if in_a(y)}
    B = {x for x in grid if s * (m - x ** 4) >= -1e-12}
    assert A and B and math.isfinite(k)
    return ('ก' if not A & B else '') + ('ข' if not (A - B) & (B - A) else '') or 'ไม่มี'
