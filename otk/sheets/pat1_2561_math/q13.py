"""ข้อ 13 — P(A) + P(B) = P(A ∪ B) + P(A ∩ B) = 1.2, so P(A′) + P(B′) = 2 − 1.2 = 0.8.

``check`` fills a sample space of 20 equally likely outcomes in every way that fits and counts complements."""
from fractions import Fraction

PARAMS = {'union': Fraction(4, 5), 'inter': Fraction(2, 5)}
ANSWER = Fraction(4, 5)
VARIANTS = [{'union': Fraction(7, 10)}, {'inter': Fraction(1, 10)}, {'union': Fraction(9, 10), 'inter': Fraction(1, 4)}]


def solve(union, inter):
    return 2 - union - inter


def check(union, inter):
    N, both, either = 20, int(20 * inter), int(20 * union)
    seen = set()
    for only_a in range(either - both + 1):
        A = set(range(both + only_a))
        B = set(range(both)) | set(range(both + only_a, either))
        assert len(A | B) == either and len(A & B) == both
        seen.add(Fraction(sum(x not in A for x in range(N)) + sum(x not in B for x in range(N)), N))
    return seen.pop() if len(seen) == 1 else None
