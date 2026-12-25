"""ข้อ 25 — 1/a + 1/b = 1, 1/a + 1/c = 1/2, 1/b + 1/c = 1/3 give a = 12/7, b = 12/5, c = −12: c < a < b.

``values`` are a ∗ b, a ∗ c, b ∗ c and the answer is (a, b, c). ``check`` writes b and c in terms of a and solves the last
equation, then applies ∗ itself."""
from fractions import Fraction

PARAMS = {'values': (1, 2, 3)}
ANSWER = (Fraction(12, 7), Fraction(12, 5), -12)
VARIANTS = [{'values': (2, 3, 4)}, {'values': (1, 1, 2)}, {'values': (3, 4, 6)}]


def solve(values):
    x, y, z = (Fraction(1, v) for v in values)
    return 2 / (x + y - z), 2 / (x + z - y), 2 / (y + z - x)


def check(values):
    p, q, r = values
    # b = pa/(a − p), c = qa/(a − q); then bc = r(b + c) becomes pqa = r(p(a − q) + q(a − p))
    g = lambda a: p * q * a - r * (p * (a - q) + q * (a - p))
    a = Fraction(g(0), g(0) - g(1))
    b, c = p * a / (a - p), q * a / (a - q)
    op = lambda x, y: x * y / (x + y) if x + y else 0
    assert (op(a, b), op(a, c), op(b, c)) == tuple(values)
    return a, b, c
