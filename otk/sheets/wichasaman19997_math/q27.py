"""ข้อ 27 — iᵃ takes the values i, −1, −i, 1. Sums equal to 1 come from {1, 1, −1} (3 orders) and {1, i, −i}
(3! = 6 orders): 9 triples.

The answer is |S|. ``solve`` works with exponents mod 4 as integer pairs; ``check`` uses complex numbers."""

from itertools import product

PARAMS = {'A': (1, 2, 3, 4), 're': 1, 'im': 0}
ANSWER = 9
VARIANTS = [{'re': 0}, {'re': -1, 'im': 1}, {'A': (1, 2, 3, 4, 5, 6)}]

_POW = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}


def solve(A=(1, 2, 3, 4), re=1, im=0):
    count = 0
    for t in product(A, repeat=3):
        s = [sum(_POW[k % 4][j] for k in t) for j in (0, 1)]
        count += s == [re, im]
    return count


def check(A=(1, 2, 3, 4), re=1, im=0):
    return sum(1 for t in product(A, repeat=3) if abs(sum(1j ** k for k in t) - complex(re, im)) < 1e-9)
