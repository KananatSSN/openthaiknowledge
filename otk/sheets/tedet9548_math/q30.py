"""ข้อ 30 — D is 6, G, H, I are 7, 8, 9 and B < A < C.

``check`` argues with the largest digit so far; s is the number of swaps."""
from itertools import permutations
from itertools import combinations

PARAMS = {'s': 3}
ANSWER = 20
VARIANTS = [{'s': 4}]


def solve(s=3):
    found = 0
    for p in permutations(range(1, 10)):
        # quick look at the first two comparisons before the whole round
        if p[0] < p[1]:
            continue
        held, swaps, met = 0, 0, set()
        for i in range(1, 9):
            met.add((held, i))
            if p[held] > p[i]:
                swaps += 1
            else:
                held = i
        found += swaps == s and (1, 2) not in met and (3, 6) in met
    return found


def check(s=3):
    # D is the largest of the first six and A > B; swaps: B, E, F, one if C < A, and what D or G meet
    found = 0
    for left in combinations(range(1, 10), 6):
        small, last = sorted(left)[:5], [k for k in range(1, 10) if k not in left]
        front = {0: 0, 1: 0}
        for a, b, c in permutations(small, 3):
            if a > b:
                front[int(c < a)] += 2
        for g in permutations(last):
            top, more = max(left), 0
            for k in g:
                more += k < top
                top = max(top, k)
            found += sum(n for extra, n in front.items() if 3 + extra + more == s)
    return found
