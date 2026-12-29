"""ข้อ 26 — n(A ∪ B) = 91, so n(B) = 91 + 35 − n(A) is at most 126 − 61 = 65.

``check`` tries every size of A only and B only."""

PARAMS = {'total': 100, 'both': 35, 'neither': 9, 'least': 61}
ANSWER = 65
VARIANTS = [{'both': 20}, {'neither': 15}, {'least': 70}]


def solve(total=100, both=35, neither=9, least=61):
    return total - neither + both - least


def check(total=100, both=35, neither=9, least=61):
    return max(both + b for a in range(total + 1) for b in range(total + 1)
               if a + b + both + neither == total and a + both >= least)
