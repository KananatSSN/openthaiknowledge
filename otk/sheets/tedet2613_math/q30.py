"""ข้อ 30 — 2 adults, 1 student and 2 children.

``check`` tries all numbers; s is the 580 baht."""
from itertools import combinations_with_replacement

PARAMS = {'s': 580}
ANSWER = 2
VARIANTS = [{'s': 620}]


def solve(s=580):
    found = [c for c in range(6) for a in range(6 - c) if 120 * 5 + 30 * a - 40 * c == s]
    return found[0] if len(found) == 1 else None


def check(s=580):
    found = {t.count(80) for t in combinations_with_replacement((150, 120, 80), 5) if sum(t) == s}
    return found.pop() if len(found) == 1 else None
