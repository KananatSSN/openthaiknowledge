"""ข้อ 15 — each term is a quarter of the one before (8,704 → 2,176 → 544 → 136), so next is 34 (option 4).

The answer is the next term of a sequence with a constant ratio. ``check`` finds the divisor by trying whole numbers."""

from fractions import Fraction

PARAMS = {'seq': [8704, 2176, 544, 136]}
ANSWER = 34
VARIANTS = [{'seq': [4374, 1458, 486, 162]}, {'seq': [5000, 1000, 200, 40]}, {'seq': [3, 6, 12, 24]}]


def solve(seq=[8704, 2176, 544, 136]):
    r = Fraction(seq[1], seq[0])
    assert all(Fraction(seq[j + 1], seq[j]) == r for j in range(len(seq) - 1))
    v = seq[-1] * r
    return int(v) if v.denominator == 1 else float(v)


def check(seq=[8704, 2176, 544, 136]):
    for k in range(2, 100):
        if all(seq[j] == seq[j + 1] * k for j in range(len(seq) - 1)):
            return seq[-1] // k if seq[-1] % k == 0 else seq[-1] / k
        if all(seq[j] * k == seq[j + 1] for j in range(len(seq) - 1)):
            return seq[-1] * k
    return None
