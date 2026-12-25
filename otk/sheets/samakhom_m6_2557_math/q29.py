"""ข้อ 29 — (9, 7, 6) = 2(1, 0, −1) + 3(1, 1, 0) + 4(1, 1, 2), and an odd power changes only the last sign: (1, −1, −10), sum −10.

``v`` is the vector and ``n`` the 2557. ``check`` multiplies by A again and again."""
from fractions import Fraction

PARAMS = {'v': (9, 7, 6), 'n': 2557}
ANSWER = -10
VARIANTS = [{'n': 2558}, {'v': (1, 2, 3), 'n': 7}, {'v': (0, 4, 1), 'n': 1}]


def solve(v, n):
    x, y, z = v
    third = Fraction(x - y + z, 2)
    return sum(v) - (2 * 4 * third if n % 2 else 0)


def check(v, n):
    A = ((0, 1, -1), (-1, 2, -1), (-2, 2, -1))
    step = lambda u: tuple(sum(p * q for p, q in zip(row, u)) for row in A)
    assert step((1, 0, -1)) == (1, 0, -1) and step((1, 1, 0)) == (1, 1, 0) and step((1, 1, 2)) == (-1, -1, -2)
    for _ in range(n):
        v = step(v)
    return sum(v)
