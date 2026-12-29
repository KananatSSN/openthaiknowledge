"""ข้อ 25 — x + 2 = 2 gives x = 0, and 4A⁻¹ = 2[[1, −1], [2, 0]].

``check`` tries whole x and tests A · (4A⁻¹) = 4I."""
from fractions import Fraction as F

PARAMS = {'inv': F(1, 2)}
ANSWER = '2, -2, 4, 0'
VARIANTS = [{'inv': 1}, {'inv': F(1, 4)}]


def solve(inv=F(1, 2)):
    k, x = 4 * inv, 1 / F(inv) - 2
    return ', '.join(str(k * v) for v in (1, -1, 2, x))


def check(inv=F(1, 2)):
    x = next(x for x in range(-50, 51) if x + 2 and F(1, x + 2) == inv)
    grid = range(-20, 21)
    cols = []
    for goal in ((4, 0), (0, 4)):
        cols.append(next((p, q) for p in grid for q in grid if (x * p + q, -2 * p + q) == goal))
    return f'{cols[0][0]}, {cols[1][0]}, {cols[0][1]}, {cols[1][1]}'
