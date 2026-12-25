"""ข้อ 23 — a = 12. Q₁ = 19.5 and Q₃ = 29.5 give b = 5; the distances below the mean add to 125, so all add to 250 and c = 250/40 = 6.25.

``others`` are the five known counts and a fills up 40. The answer is (b, c). ``check`` uses bisection and a list of the marks."""
from fractions import Fraction

PARAMS = {'others': (4, 6, 8, 4, 6)}
ANSWER = (5, Fraction(25, 4))
VARIANTS = [{'others': (5, 5, 10, 5, 5)}, {'others': (1, 9, 10, 5, 5)}, {'others': (10, 10, 5, 4, 1)}]


def solve(others):
    f = (*others[:2], 40 - sum(others), *others[2:])
    m = Fraction(sum(c * (12 + 5 * i) for i, c in enumerate(f)), 40)

    def place(want):
        below = 0
        for i, c in enumerate(f):
            if below + c >= want:
                return Fraction(19, 2) + 5 * i + Fraction(5 * (want - below), c)
            below += c
    low = sum(c * max(0, m - 12 - 5 * i) for i, c in enumerate(f))
    return (place(30) - place(10)) / 2, 2 * low / 40


def check(others):
    f = (*others[:2], 40 - sum(others), *others[2:])
    under = lambda h: sum(c * min(1, max(0, (h - 9.5 - 5 * i) / 5)) for i, c in enumerate(f))

    def place(want):
        lo, hi = 9.5, 39.5
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if under(x) < want else (lo, x)
        return lo
    data = [12 + 5 * i for i, c in enumerate(f) for _ in range(c)]
    m = sum(data) / 40
    return (place(30) - place(10)) / 2, sum(abs(x - m) for x in data) / 40
