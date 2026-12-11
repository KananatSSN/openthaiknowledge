"""ข้อ 20 — seat from chair 7 down: chair 7 needs age ≥ 6 (2 children), chair 6 needs ≥ 5 (3 minus the one seated),
… each chair down to 2 has 2 choices, and chair 1 takes the last child: 2⁶ = 64.

n children, chair k needs age ≥ k − s. ``check`` lists every seating."""
import itertools

PARAMS = {'n': 7, 's': 1}
ANSWER = 64
VARIANTS = [{'n': 5}, {'n': 6, 's': 2}, {'n': 6, 's': 0}]


def solve(n=7, s=1):
    ways = 1
    for k in range(n, 0, -1):
        allowed = n - max(1, k - s) + 1           # ages from max(1, k − s) to n
        ways *= allowed - (n - k)                 # minus the children already seated above
    return ways


def check(n=7, s=1):
    return sum(1 for perm in itertools.permutations(range(1, n + 1))
               if all(perm[k - 1] >= k - s for k in range(1, n + 1)))
