"""ข้อ II.1 — a² + b² + c² − ab − bc − ca = ½((a − b)² + (b − c)² + (c − a)²) ≤ 3 for digits: all equal (10), {k, k, k ± 1} (54) and
{k, k + 1, k + 2} (48): 112 ordered triples.

The answer is the count. ``solve`` scores each multiset and multiplies by its arrangements; ``check`` tries every ordered triple.
"""

from itertools import combinations_with_replacement, product
from math import factorial

PARAMS = {"B": 3, "top": 9}
ANSWER = 112
VARIANTS = [{"B": 1}, {"B": 0}, {"top": 5, "B": 7}]


def _q(a, b, c):
    return a * a + b * b + c * c - a * b - b * c - c * a


def solve(B=3, top=9):
    out = 0
    for t in combinations_with_replacement(range(top + 1), 3):
        if _q(*t) <= B:
            ways = factorial(3)
            for v in set(t):
                ways //= factorial(t.count(v))
            out += ways
    return out


def check(B=3, top=9):
    return sum(1 for t in product(range(top + 1), repeat=3) if _q(*t) <= B)
