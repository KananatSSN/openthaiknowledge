"""ข้อ 49 — the class middles 4.5, 14.5, … give A ≈ 1.6, not a whole number, so there is no answer; the key prints "-".

With the middles 5, 15, … A would be 5 and the answer 60, probably the intended one. ``mean`` is the 33.33, right to two places, and ``mid`` the
middle of the first class. The answer is the number of people. ``check`` tries A up to 400."""
from fractions import Fraction
from math import ceil, floor

PARAMS = {'mean': Fraction(3333, 100), 'mid': Fraction(9, 2)}
ANSWER = 'ไม่มีคำตอบ'
VARIANTS = [{'mid': 5}, {'mean': Fraction(3283, 100)}, {'mean': Fraction(59, 2)}]


def solve(mean, mid):
    e = Fraction(1, 200)
    # A = (55M − 1600 − 55·mid)/(20 + mid − M) falls as the mean M grows
    A = lambda M: (55 * M - 1600 - 55 * mid) / (20 + mid - M)
    k = ceil(A(mean + e))
    return 55 + k if 0 <= k <= floor(A(mean - e)) else 'ไม่มีคำตอบ'


def check(mean, mid):
    out = []
    for A in range(401):
        data = [mid + 10 * i for i, n in enumerate((5, 10, A, 20, 10, 10)) for _ in range(n)]
        if abs(Fraction(sum(data)) / len(data) - mean) < Fraction(1, 200):
            out.append(len(data))
    return out[0] if len(out) == 1 else 'ไม่มีคำตอบ'
