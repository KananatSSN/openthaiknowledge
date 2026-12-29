"""ข้อ 25 — −2/(ab) = 2/5 gives ab = −5, and with a + b = 4: a = 5, b = −1; A + Bᵗ = [[6, 2], [4, 3]].

``check`` tries whole a and b."""
from fractions import Fraction as F

PARAMS = {'d': F(2, 5), 's': 4}
ANSWER = 10
VARIANTS = [{'s': -4}, {'d': F(2, 3), 's': 2}]


def solve(d=F(2, 5), s=4):
    ab = -2 / d
    root = F(round(float(s * s - 4 * ab) ** 0.5))
    a, b = (s + root) / 2, (s - root) / 2
    return (1 + a) * (4 + b) - 2 * 4


def check(d=F(2, 5), s=4):
    a, b = next((a, s - a) for a in range(-50, 51) if a > s - a and a * (s - a) and F(1 * 4 - 2 * 3, a * (s - a)) == d)
    M = ((1 + a, 2 + 0), (3 + 1, 4 + b))
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]
