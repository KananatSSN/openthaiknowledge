"""ข้อ 2.10 — 4 ⊕ 3 = 7 ⊗ 3 = 10·4 = 40, and 40 ⊗ 2 = 42·38 = 1596.

The answer is (a ⊕ b) ⊗ c. ``solve`` uses A ⊗ B = A² − B²; ``check`` applies the definitions."""

PARAMS = {'a': 4, 'b': 3, 'c': 2}
ANSWER = 1596
VARIANTS = [{'c': 5}, {'a': 6}, {'a': 2, 'b': 7, 'c': 3}]


def solve(a=4, b=3, c=2):
    first = (a + b) ** 2 - b * b
    return first * first - c * c


def check(a=4, b=3, c=2):
    ot = lambda A, B: (A + B) * (A - B)
    op = lambda A, B: ot(A + B, B)
    return ot(op(a, b), c)
