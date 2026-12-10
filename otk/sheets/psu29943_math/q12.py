"""ข้อ 12 — y = −(x − 7)(x + 1): AB = 8 and the top is 16, so the area 4y runs over (0, 64]; each whole area below 64 comes from two
points C and 64 from the vertex alone: 2·63 + 1 = 127.

The answer is the count of triangles. ``solve`` counts areas; ``check`` counts points C for each whole area from the discriminant."""

from fractions import Fraction

PARAMS = {'roots': (-1, 7)}
ANSWER = 127
VARIANTS = [{'roots': (-1, 3)}, {'roots': (0, 4)}, {'roots': (-2, 4)}]


def solve(roots=(-1, 7)):
    a, b = roots
    base = b - a
    top = Fraction(base, 2) ** 2
    amax = base * top / 2
    whole = int(amax)
    return 2 * whole - (1 if amax == whole else 0)


def check(roots=(-1, 7)):
    a, b = roots
    base = b - a
    n = 0
    k = 1
    while True:
        y = Fraction(2 * k, base)
        # −(x − a)(x − b) = y  ->  x² − (a + b)x + ab + y = 0
        d = (a + b) ** 2 - 4 * (a * b + y)
        if d < 0:
            return n
        n += 1 if d == 0 else 2
        k += 1
