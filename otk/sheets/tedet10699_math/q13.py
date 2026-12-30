"""ข้อ 13 — Each quarter has 10 · 10 − 5 · 5/2.

``check`` counts half squares of 1 m; e is the 5 m from the edge."""
from fractions import Fraction

PARAMS = {'e': 5}
ANSWER = 350
VARIANTS = [{'e': 4}]


def solve(e=5):
    s = Fraction(22 - 2, 2)
    return 4 * (s * s - (s - e) ** 2 / 2)


def check(e=5):
    # one quarter: the white triangle takes the half squares outside the diagonal
    halves = 0
    k = 10 - e
    for x in range(10):
        for y in range(10):
            u, v = x - e, y - e
            if u < 0 or v < 0 or u + v > k - 1:
                halves += 2
            elif u + v == k - 1:
                halves += 1
    return 4 * Fraction(halves, 2)

