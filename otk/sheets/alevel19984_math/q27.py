"""ข้อ 27 — The expression is |z₁ + z₂|² = |4 + 3i|² = 25.

``check`` multiplies out the three terms."""

PARAMS = {'z1': (3, -2), 'z2': (1, 5)}
ANSWER = 25
VARIANTS = [{'z1': (2, 1)}, {'z2': (-4, 3)}, {'z1': (0, 7), 'z2': (5, 5)}]


def solve(z1=(3, -2), z2=(1, 5)):
    return (z1[0] + z2[0]) ** 2 + (z1[1] + z2[1]) ** 2


def check(z1=(3, -2), z2=(1, 5)):
    a, b = complex(*z1), complex(*z2)
    return abs(a * a + 2 * a * b + b * b)
