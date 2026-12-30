"""ข้อ 13 — Patricia on 5, Kimberly on 1 and Johnny on 3.

``check`` tries all orders; m is Margie's floor."""
from itertools import permutations

PARAMS = {'m': 2}
ANSWER = 4
VARIANTS = [{'m': 3}]


def solve(m=2):
    free = {1, 2, 3, 4} - {m}
    low = next(f for f in free if f + 2 in free)
    return (free - {low, low + 2}).pop()


def check(m=2):
    found = {mario for kim, margie, pat, mario, john in permutations(range(1, 6)) if margie == m and pat - 1 == 4 and john - kim == 2}
    return found.pop() if len(found) == 1 else None

