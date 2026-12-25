"""ข้อ 21 — the mean is 747/20 = 37.35; the 5th, 10th and 15th of 20 end the classes: Q₁ = 34.5, the median 37.5, Q₃ = 40.5 and the deviation 3.

``counts`` are the numbers of students. The answer is (mean, median, quartile deviation). ``check`` uses bisection."""
from fractions import Fraction

PARAMS = {'counts': (1, 4, 5, 5, 5)}
ANSWER = (Fraction(747, 20), Fraction(75, 2), 3)
VARIANTS = [{'counts': (2, 6, 8, 3, 1)}, {'counts': (4, 4, 4, 4, 4)}, {'counts': (10, 5, 3, 1, 1)}]


def solve(counts):
    n = sum(counts)

    def place(part):
        below = 0
        for i, c in enumerate(counts):
            if below + c >= part * n:
                return Fraction(57, 2) + 3 * i + 3 * (part * n - below) / c
            below += c
    q = Fraction(1, 4)
    return Fraction(sum(c * (30 + 3 * i) for i, c in enumerate(counts)), n), place(2 * q), (place(3 * q) - place(q)) / 2


def check(counts):
    under = lambda h: sum(c * min(1, max(0, (h - 28.5 - 3 * i) / 3)) for i, c in enumerate(counts))

    def place(part):
        lo, hi = 28.5, 43.5
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if under(m) < part * sum(counts) else (lo, m)
        return lo
    data = [30 + 3 * i for i, c in enumerate(counts) for _ in range(c)]
    return sum(data) / len(data), place(0.5), (place(0.75) - place(0.25)) / 2
