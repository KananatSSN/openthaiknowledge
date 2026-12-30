"""ข้อ 25 — 887 + 74 − 224.

``check`` tries all orders of the cards; c lists the four digits."""
from itertools import permutations

PARAMS = {'c': (2, 4, 7, 8)}
ANSWER = 737
VARIANTS = [{'c': (1, 4, 7, 8)}]


def solve(c=(2, 4, 7, 8)):
    a, b, d, e = sorted(c)
    # the largest digits go to the hundreds and tens above, the smallest below
    return (100 * e + 10 * e + 10 * d + d + b) - (100 * a + 10 * a + b)


def check(c=(2, 4, 7, 8)):
    best = 0
    for t in set(permutations(c + c, 8)):
        v = int(''.join(map(str, t)))
        best = max(best, v // 100000 + v // 1000 % 100 - v % 1000)
    return best

