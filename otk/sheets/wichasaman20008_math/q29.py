"""ข้อ 29 — the 91 values are the 45 evens 2 … 90 and the 46 odd-index values 7, 15, 23, …, 367. The median is the
46th smallest: below 74 sit the 36 evens 2 … 72 and the nine values 7, 15, …, 71, which is 45 values, so the 46th is 74.

aₙ = n for even n and 3 + 4n for odd n, n = 1 … N (N odd). ``solve`` counts values below a candidate; ``check`` sorts."""
from statistics import median

PARAMS = {'N': 91}
ANSWER = 74
VARIANTS = [{'N': 11}, {'N': 51}, {'N': 101}]


def solve(N=91):
    vals = lambda: (n if n % 2 == 0 else 3 + 4 * n for n in range(1, N + 1))
    need = (N + 1) // 2
    for v in sorted(set(vals())):
        if sum(1 for x in vals() if x <= v) >= need:
            return v
    return None


def check(N=91):
    return median([n if n % 2 == 0 else 3 + 4 * n for n in range(1, N + 1)])
