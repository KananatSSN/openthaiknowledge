"""ข้อ 19 — scores 6 (1 student), 7 (2), none at 8, a at 9 and b at 10, mean 8.75: 20 + 9a + 10b = 8.75(3 + a + b) gives a + 5b = 25; the mode
and median 9 need a > b and the middle at 9, and the fewest students is a = 5, b = 4: 12.

The answer is the least number of students. ``solve`` runs over b in a + 5b = 25; ``check`` over all a, b ≤ 60 with the median and mode
computed from the list.
"""

import statistics
from fractions import Fraction

PARAMS = {"mean": Fraction(35, 4)}
ANSWER = 12
VARIANTS = [{"mean": Fraction(17, 2)}, {"mean": Fraction(9)}, {"mean": Fraction(43, 5)}]


def _ok(a, b, mean):
    data = [6, 7, 7] + [9] * a + [10] * b
    if Fraction(sum(data), len(data)) != mean:
        return False
    counts = {v: data.count(v) for v in set(data)}
    top = max(counts.values())
    return statistics.median(data) == 9 and [v for v, c in counts.items() if c == top] == [9]


def solve(mean=Fraction(35, 4)):
    # (9 − mean)·a + (10 − mean)·b = 3·mean − 20
    best = None
    for b in range(0, 200):
        a = (3 * mean - 20 - (10 - mean) * b) / (9 - mean) if mean != 9 else None
        if a is None:
            if 3 * mean - 20 == (10 - mean) * b:
                for a2 in range(b + 1, 400):
                    if _ok(a2, b, mean):
                        best = min(best or 10 ** 9, 3 + a2 + b)
                        break
            continue
        if a.denominator == 1 and a > 0 and _ok(int(a), b, mean):
            best = min(best or 10 ** 9, 3 + int(a) + b)
    return best


def check(mean=Fraction(35, 4)):
    sizes = [3 + a + b for a in range(0, 400) for b in range(0, 200) if _ok(a, b, mean)]
    return min(sizes) if sizes else None
