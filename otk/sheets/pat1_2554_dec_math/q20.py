"""ข้อ 20 — A ∪ B′ is everything outside B − A: 1 − 0.2 = 0.8.

``b_only`` = P(B − A), ``b`` = P(B), ``cover`` = P(A′ ∪ B), in tenths. The other two values only have to be possible.
``check`` builds 10 equal outcomes."""
from fractions import Fraction

PARAMS = {'b_only': 2, 'b': 6, 'cover': 8}
ANSWER = Fraction(4, 5)
VARIANTS = [{'b_only': 1}, {'b_only': 5, 'b': 7}, {'b_only': 3, 'b': 3, 'cover': 5}]


def solve(b_only, b, cover):
    return Fraction(10 - b_only, 10)


def check(b_only, b, cover):
    U = set(range(10))
    B = set(range(b))
    A = set(range(b_only, b)) | set(range(b, b + 10 - cover))
    assert len(B - A) == b_only and len((U - A) | B) == cover
    return Fraction(len(A | (U - B)), 10)
