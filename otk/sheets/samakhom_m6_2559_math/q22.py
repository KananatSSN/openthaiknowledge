"""ข้อ 22 — swapping a subset with its complement: of the 5 odd and 4 even numbers, exactly one of the two has more odd ones. 2⁸ = 256.

``n`` is the 9. ``solve`` adds products of combinations; ``check`` lists the subsets."""
from math import comb

PARAMS = {'n': 9}
ANSWER = 256
VARIANTS = [{'n': 4}, {'n': 7}, {'n': 10}]


def solve(n):
    return sum(comb((n + 1) // 2, i) * comb(n // 2, j) for i in range(n + 1) for j in range(i))


def check(n):
    odd = sum(1 << k for k in range(0, n, 2))             # bit k stands for k + 1
    return sum((s & odd).bit_count() > (s & ~odd).bit_count() for s in range(2 ** n))
