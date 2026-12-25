"""ข้อ 25 — such a matrix is a permutation matrix with one more 1: 3 swaps with 4 places off the diagonal, 2 cycles with all 6: 24.

``top`` is the largest sum on the diagonal. ``check`` tries all places of the four 1s."""
from itertools import combinations

PARAMS = {'top': 1}
ANSWER = 24
VARIANTS = [{'top': 0}, {'top': 2}, {'top': 3}]


def solve(top):
    # (how many permutations, their sum on the diagonal, free places on it and off it)
    return sum(k * ((off if t <= top else 0) + (on if t + 1 <= top else 0))
               for k, t, on, off in ((1, 3, 0, 6), (3, 1, 2, 4), (2, 0, 3, 3)))


def check(top):
    count = 0
    for ones in combinations(range(9), 4):
        a, b, c, d, e, f, g, h, i = (int(k in ones) for k in range(9))
        count += a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g) != 0 and a + e + i <= top
    return count
