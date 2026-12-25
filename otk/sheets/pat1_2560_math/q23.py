"""ข้อ 23 — 0 < a < 1 gives f(a) = 2 and g(2) = 2/5; 0 < g(b) ≤ ½ gives f(g(b)) = 2. The sum is 2.4.

f(x) = |x − k| + |x + k| and a + b = ``total``. ``check`` evaluates at many a and b and confirms the sum never changes."""
from fractions import Fraction

PARAMS = {'k': 1, 'total': 1}
ANSWER = Fraction(12, 5)
VARIANTS = [{'k': 2}, {'k': 3, 'total': 2}, {'k': Fraction(1, 2), 'total': Fraction(1, 2)}]


def solve(k, total):
    assert total <= k and k >= Fraction(1, 2)            # a ≤ k and g(b) ≤ ½ ≤ k
    return Fraction(2 * k) / (4 * k * k + 1) + 2 * k


def check(k, total):
    f, g = (lambda x: abs(x - k) + abs(x + k)), (lambda x: Fraction(x) / (x * x + 1))
    seen = {g(f(a)) + f(g(total - a)) for a in (total * Fraction(i, 30) for i in range(1, 30))}
    return seen.pop() if len(seen) == 1 else None
