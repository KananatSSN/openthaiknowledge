"""ข้อ 14 — P₁ meets the y-axis where ay² + by + c = 0 and P₂ where cy² + by + a = 0: both have discriminant b² − 4ac, so all three
statements hold (option 1).

The answer is the option. ``r`` bounds the coefficients ``check`` tries (whole numbers, non-zero); ``check`` counts meeting points
from each parabola's vertex."""

from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = 1
VARIANTS = [{'r': 2}, {'r': 4}, {'r': 5}]


def solve(r=3):
    from itertools import product
    vals = [v for v in range(-r, r + 1) if v]
    same = all(b * b - 4 * a * c == b * b - 4 * c * a for a, b, c in product(vals, repeat=3))
    st = (same, same, same)
    table = {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4, (False, False, False): 5}
    return table.get(st)


def check(r=3):
    from itertools import product
    vals = [v for v in range(-r, r + 1) if v]

    def hits(a, b, c):                     # where a·y² + b·y + c crosses zero, from the vertex value
        v = Fraction(c) - Fraction(b * b, 4 * a)
        return 2 if v * a < 0 else (1 if v == 0 else 0)

    st = [True, True, True]
    for a, b, c in product(vals, repeat=3):
        h1, h2 = hits(a, b, c), hits(c, b, a)
        st[0] &= h1 != 2 or h2 == 2
        st[1] &= h1 != 1 or h2 == 1
        st[2] &= h1 != 0 or h2 == 0
    table = {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4, (False, False, False): 5}
    return table.get(tuple(st))
