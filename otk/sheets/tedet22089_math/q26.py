"""ข้อ 26 — 5 had only item 3 right, 1 only item 1 and so 5 items 1 and 2.

``check`` tries all distributions; k is the number with one item right."""
PARAMS = {'k': 10}
ANSWER = 17
VARIANTS = [{'k': 11}]


def solve(k=10):
    only3 = 20 - 7 - 2 - 6
    only1 = k - 4 - only3
    both12 = 30 - 4 - 7 - 2 - 6 - only1 - only3
    return 4 + both12 + 2 + 6


def check(k=10):
    found = {4 + ab + 2 + 6 for a in range(12) for c in range(12) for ab in range(12) if a + 4 + c + ab + 7 + 2 + 6 == 30 and a + 4 + c == k and c + 7 + 2 + 6 == 20}
    return found.pop() if len(found) == 1 else None

