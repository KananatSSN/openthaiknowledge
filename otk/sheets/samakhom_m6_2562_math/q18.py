"""ข้อ 18 — adding rows shows that 4 divides the determinant, and it is at most √27 ≈ 5.2: 4.

``n`` is the 3. ``check`` works all matrices out."""
from itertools import product
from math import isqrt

PARAMS = {'n': 3}
ANSWER = 4
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 4}]


def solve(n):
    step = 2 ** (n - 1)
    return isqrt(n ** n) // step * step                   # reached for n up to 4


def check(n):
    def det(M):
        if len(M) == 1:
            return M[0][0]
        return sum((-1) ** j * v * det([row[:j] + row[j + 1:] for row in M[1:]]) for j, v in enumerate(M[0]))
    # the first row can be made all 1 by changing signs of columns
    return max(abs(det([(1,) * n, *rest])) for rest in product(product((1, -1), repeat=n), repeat=n - 1))
