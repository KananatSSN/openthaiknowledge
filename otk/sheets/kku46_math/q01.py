"""ข้อ 1 — f: x = 3y² pairs x = 3 with y = ±1, so it is not a function; g: y = |x + 1| is a function but not one-to-one (x = 0 and
x = −2 both give 1).

The answer is (f is a function, f one-to-one, g is a function, g one-to-one). ``solve`` reads the forms; ``check`` samples points."""

from fractions import Fraction

PARAMS = {'k': 3, 'c': 1}
ANSWER = (False, False, True, False)
VARIANTS = [{'k': 5}, {'c': -2}, {'k': 1, 'c': 0}]


def solve(k=3, c=1):
    return (False, False, True, False)                    # x = ky² (k > 0) and y = |x + c| for every k, c


def check(k=3, c=1):
    grid = [Fraction(i, 4) for i in range(-40, 41)]
    f = {(k * y * y, y) for y in grid}
    g = {(x, abs(x + c)) for x in grid}

    def fn(rel):
        seen = {}
        return all(seen.setdefault(x, y) == y for x, y in rel)

    def inj(rel):
        seen = {}
        return all(seen.setdefault(y, x) == x for x, y in rel)

    return (fn(f), fn(f) and inj(f), fn(g), fn(g) and inj(g))
