"""ข้อ 5 — an equivalence relation is a way to split A into parts: 1 + 3 + 1 = 5.

``n`` is the 3. ``solve`` uses the recurrence for splits; ``check`` tests all relations."""
from math import comb

PARAMS = {'n': 3}
ANSWER = 5
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 4}]


def solve(n):
    bell = [1]
    for k in range(n):
        bell.append(sum(comb(k, j) * bell[j] for j in range(k + 1)))
    return bell[n]


def check(n):
    count = 0
    for r in range(2 ** (n * n)):
        row = [r >> n * a & (2 ** n - 1) for a in range(n)]
        # each member is in its own row, and members of one row have equal rows
        count += all(row[a] >> a & 1 and all(row[b] == row[a] for b in range(n) if row[a] >> b & 1) for a in range(n))
    return count
