"""ข้อ 4 — 4 − x ≥ 0 and 4 − x ≤ 5 give [−1, 4].

``p`` and ``q`` are the 5 and 4. The answer is the two ends. ``check`` tests tenths."""
from fractions import Fraction

PARAMS = {'p': 5, 'q': 4}
ANSWER = (-1, 4)
VARIANTS = [{'p': 2}, {'q': 0}, {'p': 9, 'q': 1}]


def solve(p, q):
    return q - p, q


def check(p, q):
    def inside(x):
        if q - x < 0:
            return False
        square = q - x                                    # g(x)²
        return p - square >= 0
    X = [x for x in (Fraction(k, 10) for k in range(-300, 301)) if inside(x)]
    assert len(X) == 10 * (X[-1] - X[0]) + 1
    return X[0], X[-1]
