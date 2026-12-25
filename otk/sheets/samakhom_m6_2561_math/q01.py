"""ข้อ 1 — A = ∅, B = {∅}, C = {∅, {∅}} fits (1); A ∩ B = A − (A − B), so (2) follows. Both are true.

``have`` is the operation the family is closed under (− is difference) and ``want`` the one claimed. The answer is ((1), (2)). ``check``
tests all families of subsets of a set of three."""
from itertools import combinations

PARAMS = {'have': '-', 'want': '&'}
ANSWER = (True, True)
VARIANTS = [{'want': '|'}, {'have': '^'}, {'have': '|', 'want': '&'}]


def do(sign, x, y):
    return x & ~y if sign == '-' else x & y if sign == '&' else x | y if sign == '|' else x ^ y


def solve(have, want):
    made = {0b1100, 0b1010}                               # A and B on their four regions
    while True:
        more = made | {do(have, x, y) for x in made for y in made}
        if more == made:
            return True, do(want, 0b1100, 0b1010) in made
        made = more


def check(have, want):
    levels = [frozenset()]
    for _ in range(3):
        levels = list({frozenset(c) for r in range(3) for c in combinations(levels, r)} | set(levels))[:40]
    first = any(a <= b and b in c and a in b and b <= c for a in levels for b in levels for c in levels)
    second = True
    for family in range(1, 255):
        F = [s for s in range(8) if family >> s & 1]
        closed = lambda sign: all(family >> (do(sign, x, y) & 7) & 1 for x in F for y in F)
        second &= not closed(have) or closed(want)
    return first, second
