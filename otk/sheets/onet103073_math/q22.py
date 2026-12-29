"""ข้อ 22 — a = 6 and d = 4, so the sum 2n² is 288 at n = 12; b = 46 and a + b = 52.

``check`` adds terms until the total is reached."""
import math
from fractions import Fraction

PARAMS = {'first': 2, 'third': 10, 'total': 288}
ANSWER = 52
VARIANTS = [{'total': 200}, {'first': 4, 'third': 10, 'total': 209}, {'total': 450}]


def solve(first=2, third=10, total=288):
    d = Fraction(third - first, 2)
    half = first - d / 2                                    # (d/2)n² + half·n = total
    n = round((-half + math.sqrt(half ** 2 + 2 * d * total)) / d)
    return first + d + first + (n - 1) * d


def check(first=2, third=10, total=288):
    d = Fraction(third - first, 2)
    term, left = Fraction(first), Fraction(total)
    while True:
        left -= term
        if left <= 0:
            break
        term += d
    assert left == 0
    return first + d + term
