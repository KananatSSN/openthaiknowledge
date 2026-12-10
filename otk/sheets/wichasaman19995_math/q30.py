"""ข้อ 30 — A² = [a² b(a + c); 0 c²] = I needs a, c = ±1 and b(a + c) = 0: the 2 pairs with c = −a take any
of 5 b, the 2 with c = a need b = 0, so 12.

The answer is how many upper-triangular A with entries from S satisfy A⁻¹ = A. ``check`` multiplies
every matrix by itself."""

from itertools import product

PARAMS = {'S': (-2, -1, 0, 1, 2)}
ANSWER = 12
VARIANTS = [{'S': (-1, 0, 1)}, {'S': (-3, -2, -1, 0, 1, 2, 3)}, {'S': (1, 2, 3)}]


def solve(S=(-2, -1, 0, 1, 2)):
    units = [x for x in S if x * x == 1]
    opposite = sum(1 for a in units for c in units if a + c == 0)
    same = sum(1 for a in units for c in units if a + c != 0)
    return opposite * len(S) + same * (0 in S)


def check(S=(-2, -1, 0, 1, 2)):
    count = 0
    for a, b, c in product(S, repeat=3):
        m = ((a, b), (0, c))
        sq = tuple(tuple(sum(m[i][k] * m[k][j] for k in range(2)) for j in range(2)) for i in range(2))
        count += sq == ((1, 0), (0, 1))
    return count
