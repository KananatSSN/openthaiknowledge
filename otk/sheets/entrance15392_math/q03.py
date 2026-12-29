"""ข้อ 3 — S is any subset of {a, b, 3, c}: 2⁴ = 16. (48 = 64 − 16 counts the subsets that do meet B.)

``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'B': (1, 2)}
ANSWER = 16
VARIANTS = [{'B': (1, 2, 3)}]


def solve(B=(1, 2)):
    return 2 ** (6 - len(B))


def check(B=(1, 2)):
    A = (1, 'a', 2, 'b', 3, 'c')
    return sum(not set(s) & set(B) for k in range(7) for s in combinations(A, k))
