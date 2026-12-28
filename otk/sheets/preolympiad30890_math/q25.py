"""ข้อ 25 — x³ − 6x² + 11x − 6 = (x − 1)(x − 2)(x − 3), so x − 4 is not a factor.

The cubic has roots ``roots``; the answer lists which of x − 1 … x − 4 are not factors.
``check`` divides synthetically."""

PARAMS = {'roots': (1, 2, 3)}
ANSWER = (4,)
VARIANTS = [{'roots': (1, 2, 4)}, {'roots': (2, 3, 4)}, {'roots': (1, 1, 3)}]


def solve(roots=(1, 2, 3)):
    return tuple(r for r in (1, 2, 3, 4) if r not in roots)


def check(roots=(1, 2, 3)):
    a, b, c = roots
    coeffs = (1, -(a + b + c), a * b + b * c + c * a, -a * b * c)

    def remainder(r):
        value = 0
        for k in coeffs:
            value = value * r + k
        return value

    return tuple(r for r in (1, 2, 3, 4) if remainder(r))
