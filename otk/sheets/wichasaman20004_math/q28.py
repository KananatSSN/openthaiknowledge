"""ข้อ 28 — with quartile positions (n + 1)/4 = 1.5, 3 and 4.5: Q₁ = (x₁ + x₂)/2 = 2, Q₂ = x₃ = 9, Q₃ = (x₄ + x₅)/2 = 10, so the
sum is 4 + 9 + 20 = 33 and the mean 6.6.

The answer is the mean of five values. ``check`` builds a concrete sorted data set and recomputes its
quartiles by the position rule."""

from fractions import Fraction

PARAMS = {'q1': 2, 'q2': 9, 'q3': 10}
ANSWER = Fraction(33, 5)
VARIANTS = [{'q3': 15}, {'q1': 0, 'q2': 1, 'q3': 2}, {'q1': 5, 'q2': 6, 'q3': 20}]


def solve(q1=2, q2=9, q3=10):
    return Fraction(2 * q1 + q2 + 2 * q3, 5)


def check(q1=2, q2=9, q3=10):
    lo = min(Fraction(q1), Fraction(q2 - q1, 4))
    x = [q1 - lo, q1 + lo, Fraction(q2), q3 - Fraction(q3 - q2, 4), q3 + Fraction(q3 - q2, 4)]
    assert x == sorted(x)
    q = lambda pos: x[int(pos) - 1] + (pos - int(pos)) * (x[int(pos)] - x[int(pos) - 1]) if pos != int(pos) else x[int(pos) - 1]
    assert (q(Fraction(3, 2)), q(Fraction(3)), q(Fraction(9, 2))) == (q1, q2, q3)
    return sum(x) / 5
