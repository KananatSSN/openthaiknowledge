"""ข้อ 21 — 8, 8, 8, 5 and 7, 7, 7, 8.

``check`` picks all hands of four cards; t is the sum 29."""
from itertools import combinations_with_replacement

PARAMS = {'t': 29}
ANSWER = 5
VARIANTS = [{'t': 26}]


def solve(t=29):
    hands = [(a, t - 3 * a) for a in range(2, 11) if 2 <= t - 3 * a <= 10 and t != 4 * a]
    return min(min(h) for h in hands if 8 in h)


def check(t=29):
    best = 11
    for hand in combinations_with_replacement(range(2, 11), 4):
        if sum(hand) == t and 8 in hand and sorted(map(hand.count, set(hand))) == [1, 3]:
            best = min(best, hand[0])
    return best

