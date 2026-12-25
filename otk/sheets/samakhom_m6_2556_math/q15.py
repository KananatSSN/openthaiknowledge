"""ข้อ 15 — the foci of xy = 1 are (√2, √2) and (−√2, −√2), so (1) is false; the rows of AAᵀ are multiples of one row, so (2) is true.

``c`` is the 1 of xy = 1 and ``n`` the 2556. The answer is ((1), (2)). ``check`` measures distances and compares two rows."""
import math

PARAMS = {'c': 1, 'n': 2556}
ANSWER = (False, True)
VARIANTS = [{'c': 2}, {'n': 1}, {'c': 2, 'n': 3}]


def solve(c, n):
    return 2 * c == 2 ** 2, n > 1


def check(c, n):
    gaps = [math.dist((x, c / x), (-2, -2)) - math.dist((x, c / x), (2, 2)) for x in (0.2, 0.9, 1, 3, 11)]
    A = [k % 7 - 2 for k in range(n)]
    if n == 1:
        return max(gaps) - min(gaps) < 1e-9, A[0] * A[0] == 0
    p, q = ([A[i] * v for v in A] for i in (0, 1))
    return max(gaps) - min(gaps) < 1e-9, all(p[0] * v == q[0] * u for u, v in zip(p, q))
