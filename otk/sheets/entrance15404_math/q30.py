"""ข้อ 30 — Two conditions fix a line, because only the ratios of a, b and c matter. L₂ has slope −1, and 1 to 4 follow from the slopes.

``check`` tests the statements on numbers."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'needed': 3}                          # the number of conditions in statement 5
ANSWER = '5'
VARIANTS = [{'needed': 2}]


def solve(needed=3):
    return '5' if needed != 2 else 'ไม่มี'


def check(needed=3):
    R = [v for v in range(-3, 4) if v]
    one = all(a * 1 + b * F(-a, b) == 0 for a in R for b in R)           # (1, m₁) runs along L₃
    m2 = F(1 + 2, -2 - 1)
    two = all(m2 * F(-a, -a) == -1 for a in R)   # b = −a: L₃ has slope 1
    three = -1 / m2 == 1 and 2 - 2 == 0
    four = -F(1, 1) == m2 and 0 + -3 + 3 == 0
    # lines through (0, 1) and (2, 2): all the triples are multiples of one, so two conditions are enough
    T = [t for t in product(range(-4, 5), repeat=3) if any(t[:2]) and t[1] + t[2] == 0 and 2 * t[0] + 2 * t[1] + t[2] == 0]
    enough = all(p[0] * q[1] == p[1] * q[0] and p[0] * q[2] == p[2] * q[0] for p in T for q in T)
    five = needed == 2 and enough
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
