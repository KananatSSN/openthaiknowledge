"""ข้อ 59 — PROPORTION has P², R², O³, T, I, N; count the choices and the arrangements of 4 letters and subtract: 705.

``solve`` multiplies counting polynomials; ``check`` lists them all."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial

PARAMS = {'word': 'PROPORTION'}
ANSWER = 705
VARIANTS = [{'word': 'BANANA'}]


def solve(word='PROPORTION'):
    chosen, arranged = [1, 0, 0, 0, 0], [Fraction(1), 0, 0, 0, 0]
    for m in Counter(word).values():
        chosen = [sum(chosen[k - j] for j in range(min(m, k) + 1)) for k in range(5)]
        arranged = [sum(arranged[k - j] / Fraction(factorial(j)) for j in range(min(m, k) + 1)) for k in range(5)]
    return factorial(4) * arranged[4] - chosen[4]


def check(word='PROPORTION'):
    return len(set(permutations(word, 4))) - len({tuple(sorted(c)) for c in combinations(word, 4)})
