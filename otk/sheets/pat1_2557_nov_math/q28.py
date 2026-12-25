"""ข้อ 28 — Q₁ = (x₁ + x₂)/2 and Q₃ = (x₄ + x₅)/2, so the mean is also 15. The deviations add to 14 = (x₄ + x₅) − (x₁ + x₂) =
2(Q₃ − Q₁), and the quartile deviation is 3.5.

``md`` is the mean deviation. ``check`` searches for whole data."""
from fractions import Fraction

PARAMS = {'md': Fraction(14, 5), 'median': 15}
ANSWER = Fraction(7, 2)
VARIANTS = [{'md': 4}, {'md': Fraction(16, 5), 'median': 20}, {'md': 2}]


def solve(md, median):
    return 5 * md / Fraction(4)


def check(md, median):
    found = set()
    for a in range(median - 15, median):
        for b in range(a + 1, median):
            for d in range(median + 1, median + 16):
                e = 4 * median - a - b - d
                if e > d:
                    data = (a, b, median, d, e)
                    mean = Fraction(sum(data), 5)
                    if sum(abs(x - mean) for x in data) / 5 == md:
                        found.add((Fraction(d + e, 2) - Fraction(a + b, 2)) / 2)
    return found.pop() if len(found) == 1 else None
