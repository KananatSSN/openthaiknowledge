"""ข้อ 25 — {3, 3, 3}, {2, 4, 4} and {2, 3, 6} give 1 + 3 + 6 = 10 ordered triples.

1/a + 1/b + 1/c = 1/n. ``solve`` lists a ≤ b ≤ c and counts orders; ``check`` counts triples."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'n': 1}
ANSWER = 10
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 4}]


def solve(n=1):
    total = 0
    for a in range(n + 1, 3 * n + 1):
        rest = Fraction(1, n) - Fraction(1, a)
        for b in range(max(a, int(1 / rest)), int(2 / rest) + 1):
            left = rest - Fraction(1, b)
            if left > 0 and left.numerator == 1 and left.denominator >= b:
                total += len(set(permutations((a, b, left.denominator))))
    return total


def check(n=1):
    count = 0
    for a in range(n + 1, n * (n + 1) * (n * (n + 1) + 1) + 1):
        # 1/b + 1/c = (a − n)/(na):  (pb − q)(pc − q) = q²
        p, q = a - n, n * a
        count += sum(1 for d in range(1, q + 1) if q * q % d == 0 and (d + q) % p == 0 and (q * q // d + q) % p == 0)
        count += sum(1 for d in range(1, q) if q * q % d == 0 and (d + q) % p == 0 and (q * q // d + q) % p == 0)
    return count
