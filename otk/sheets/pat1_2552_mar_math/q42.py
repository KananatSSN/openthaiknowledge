"""ข้อ 42 — the mean is 595/40 = 14.875, the median 14.5 and the mode in the class 9–11: the median is the larger.

``counts`` are the numbers of children. The answer is (mean, whether the median is larger than the mode). ``check`` finds the median by
bisection and takes the middle of the fullest class as the mode."""
from fractions import Fraction

PARAMS = {'counts': (15, 5, 5, 10, 5)}
ANSWER = (Fraction(119, 8), True)
VARIANTS = [{'counts': (5, 5, 10, 15, 5)}, {'counts': (5, 15, 5, 10, 5)}, {'counts': (2, 3, 5, 10, 20)}]


def solve(counts):
    n, below = sum(counts), 0
    mean = Fraction(sum(k * (10 + 3 * i) for i, k in enumerate(counts)), n)
    for i, k in enumerate(counts):
        if 2 * (below + k) >= n:
            median = Fraction(17, 2) + 3 * i + 3 * (Fraction(n, 2) - below) / k
            break
        below += k
    j = counts.index(max(counts))
    side = lambda i: counts[j] - (counts[i] if 0 <= i < len(counts) else 0)
    mode = Fraction(17, 2) + 3 * j + Fraction(3 * side(j - 1), side(j - 1) + side(j + 1))
    return mean, median > mode


def check(counts):
    under = lambda h: sum(k * min(1, max(0, (h - 8.5 - 3 * i) / 3)) for i, k in enumerate(counts))
    lo, hi = 8.5, 23.5
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if under(m) < sum(counts) / 2 else (lo, m)
    data = [10 + 3 * i for i, k in enumerate(counts) for _ in range(k)]
    return Fraction(sum(data), len(data)), lo > max(data, key=data.count)
