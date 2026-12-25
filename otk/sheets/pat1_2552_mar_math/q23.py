"""ข้อ 23 — adding equations: −2y = −2, x = 2z, x + z = −3: (−2, 1, −1). The squares add to 6: choice 1; the sum is −2, the product 2, xy/z = 2.

``rhs`` are the right sides. The answer lists the true choices. ``check`` tries whole numbers."""
from fractions import Fraction

PARAMS = {'rhs': (-5, -6, 4)}
ANSWER = (1,)
VARIANTS = [{'rhs': (-1, -6, 2)}, {'rhs': (-5, -2, -2)}, {'rhs': (-1, -1, -1)}]


def pick(x, y, z):
    right = (x * x + y * y + z * z == 6, x + y + z == 2, x * y * z == 6, z != 0 and x * y == -2 * z)
    return tuple(i for i, r in enumerate(right, 1) if r)


def solve(rhs):
    p, q, r = rhs
    y = Fraction(-(q + r), 2)
    # x − 2z = p + r + y and x + z = q + 3y
    z = (q + 3 * y - (p + r + y)) / 3
    return pick(q + 3 * y - z, y, z)


def check(rhs):
    R = range(-9, 10)
    out = [(x, y, z) for x in R for y in R for z in R if (2 * x - 2 * y - z, x - 3 * y + z, -x + y - z) == tuple(rhs)]
    return pick(*out[0]) if len(out) == 1 else None
