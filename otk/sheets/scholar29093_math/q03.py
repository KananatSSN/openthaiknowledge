"""ข้อ 3 — Every pair lies in exactly one set and a set holds 3 pairs: n = C(15, 2)/3 = 35.

``check`` builds such a family and tests the pairs; the variant has 9 members."""
from itertools import combinations

PARAMS = {'v': 15}
ANSWER = 35
VARIANTS = [{'v': 9}]


def solve(v=15):
    return v * (v - 1) // 2 // 3


def check(v=15):
    if v == 15:
        sets = [t for t in combinations(range(1, 16), 3) if t[0] ^ t[1] ^ t[2] == 0]
    else:
        sets = [t for t in combinations(range(9), 3) if sum(x // 3 for x in t) % 3 == 0 and sum(x % 3 for x in t) % 3 == 0]
    pairs = [p for t in sets for p in combinations(t, 2)]
    assert len(pairs) == len(set(pairs)) == v * (v - 1) // 2
    return len(sets)
