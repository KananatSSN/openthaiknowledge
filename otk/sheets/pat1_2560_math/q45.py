"""ข้อ 45 — P rises with x and falls with y: the greatest value is at (5, 0), 5a = 15; the least is at (1, 15/(2b)),
3 − 225/(2b) = −8.25, b = 10. a² + b² = 109.

``low`` and ``high`` are the extreme values. ``check`` evaluates P at the corners found from pairs of lines, for a and b on
a grid of halves."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'low': Fraction(-33, 4), 'high': 15}
ANSWER = 109
VARIANTS = [{'low': Fraction(-39, 2)}, {'high': 20, 'low': Fraction(-7, 2)}, {'high': 10, 'low': Fraction(-41, 2)}]


def solve(low, high):
    a = Fraction(high, 5)
    b = Fraction(225, 2) / (a - low)
    return a * a + b * b


def check(low, high):
    found = set()
    for i in range(1, 17):
        for j in range(1, 41):
            a, b = Fraction(i, 2), Fraction(j, 2)
            rows = ((-3, -b, -9), (3, 2 * b, 18), (-1, 0, -1), (1, 0, 5), (0, -1, 0))
            values = []
            for (p, q, r), (s, t, u) in combinations(rows, 2):
                den = p * t - q * s
                if den:
                    x, y = Fraction(r * t - q * u) / den, Fraction(p * u - r * s) / den
                    if all(k * x + m * y <= n for k, m, n in rows):
                        values.append(a * x - 15 * y)
            if min(values) == low and max(values) == high:
                found.add(a * a + b * b)
    return found.pop() if len(found) == 1 else None
