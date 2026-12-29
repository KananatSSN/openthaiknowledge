"""ข้อ 23 — The sum of cubes: (11x + 1)((11x)² − 11x + 1) = (11x)³ + 1; the answer is the coefficients.

11 is ``k``. ``check`` multiplies the polynomials."""

PARAMS = {'k': 11}
ANSWER = (1331, 0, 0, 1)
VARIANTS = [{'k': 2}, {'k': 5}, {'k': -3}]


def solve(k=11):
    return (k ** 3, 0, 0, 1)


def check(k=11):
    out = [0] * 4
    for i, a in enumerate((k, 1)):
        for j, b in enumerate((k * k, -k, 1)):
            out[i + j] += a * b
    return tuple(out)
