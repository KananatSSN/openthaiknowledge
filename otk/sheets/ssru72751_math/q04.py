"""ข้อ 2.2 — 3 ∗ 4 = 3·16 ≡ 3, 2 ∗ 3 = 2·9 ≡ 3, 1 ∗ 3 = 9 ≡ 4: 1 ∗ (2 ∗ (3 ∗ 4)) = 4.

The answer is the value. ``solve`` reads the table of ข้อ 2.1; ``check`` multiplies out.
"""

from .q03 import solve as _table

PARAMS = {"w": (1, 2, 3, 4)}
ANSWER = 4
VARIANTS = [{"w": (4, 3, 2, 1)}, {"w": (2, 2, 2, 2)}, {"w": (3, 1, 4, 2)}]


def solve(w=(1, 2, 3, 4)):
    T = _table(5)
    a, b, c, d = w
    return T[a - 1][T[b - 1][T[c - 1][d - 1] - 1] - 1]


def check(w=(1, 2, 3, 4)):
    def op(x, y):
        return x * y * y % 5

    a, b, c, d = w
    return op(a, op(b, op(c, d)))
