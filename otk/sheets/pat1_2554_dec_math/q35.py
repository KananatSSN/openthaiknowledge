"""ข้อ 35 — Q₁ is half-way between the first two, so they add to 28. The mode 15 must appear twice: 13, 15, 15, and then 20 (range 7) and
17 (sum 80). The variance is 28/5 = 5.6.

``mean``, ``q1`` and ``spread`` are the 16, 14 and 7. ``check`` tries all lists of whole numbers."""
from fractions import Fraction

PARAMS = {'mean': 16, 'q1': 14, 'spread': 7}
ANSWER = Fraction(28, 5)
VARIANTS = [{'spread': 9}, {'q1': Fraction(29, 2)}, {'mean': 17, 'spread': 10}]


def solve(mean, q1, spread):
    first = 2 * q1 - 15
    last = first + spread
    data = (first, 15, 15, 5 * mean - first - 30 - last, last)
    assert 15 <= data[3] <= last
    return sum((v - mean) ** 2 for v in data) / Fraction(5)


def check(mean, q1, spread):
    out = set()
    for a in range(16):
        for b in range(a, 16):
            for d in range(15, 41):
                data = (a, b, 15, d, a + spread)
                if a + b != 2 * q1 or d > a + spread or sum(data) != 5 * mean:
                    continue
                if all(data.count(v) < data.count(15) for v in data if v != 15):
                    out.add(Fraction(sum(v * v for v in data), 5) - mean ** 2)
    return out.pop() if len(out) == 1 else None
