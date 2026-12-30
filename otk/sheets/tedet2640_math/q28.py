"""ข้อ 28 — The cards are 1, 1, 4, 6, 7 and 9: 22, 20, 19.

``check`` tries all sets of six cards; d is D's 24."""
from itertools import combinations, combinations_with_replacement

PARAMS = {'d': 24}
ANSWER = 19
VARIANTS = [{'d': 12}]


def solve(d=24):
    cards = [1, 1, 6, 7, 9, d // 6]
    return sorted({sum(t) for t in combinations(cards, 3)}, reverse=True)[2]


def check(d=24):
    found = set()
    for cards in combinations_with_replacement(range(1, 10), 6):
        made = {a * b for a, b in combinations(cards, 2)}
        if {1, 54, 63, d} <= made:
            found.add(sorted({sum(t) for t in combinations(cards, 3)})[-3])
    return found.pop() if len(found) == 1 else None

