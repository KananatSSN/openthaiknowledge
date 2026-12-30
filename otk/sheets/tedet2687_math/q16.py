"""ข้อ 16 — 556, 566, 596, 656, 956.

``check`` lays the cards in every order; f is the number of cards with 5."""
from itertools import permutations
from itertools import product

PARAMS = {'f': 2}
ANSWER = 5
VARIANTS = [{'f': 1}]


def solve(f=2):
    found = set()
    for cards in permutations(['5'] * f + ['69'] * 2, 3):
        for text in product(*cards):
            if text[2] == '6':
                found.add(text)
    return len(found)


def check(f=2):
    count = 0
    for n in range(100, 1000, 2):
        t = str(n)
        count += set(t) <= set('569') and t.count('5') <= f and t.count('6') + t.count('9') <= 2
    return count

