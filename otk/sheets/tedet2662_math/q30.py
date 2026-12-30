"""ข้อ 30 — 6809 becomes 6089.

``check`` turns every number round; d is the 720."""
from itertools import permutations

PARAMS = {'d': 720}
ANSWER = 8
VARIANTS = [{'d': 90}]


def solve(d=720):
    turn = {0: 0, 1: 1, 6: 9, 8: 8, 9: 6}
    found = {b for a, b, c, e in permutations(turn, 4) if a and turn[e] and 1000 * a + 100 * b + 10 * c + e - (1000 * turn[e] + 100 * turn[c] + 10 * turn[b] + turn[a]) == d}
    return found.pop() if len(found) == 1 else None


def check(d=720):
    found = set()
    for v in range(1000, 10000):
        s = str(v)
        if len(set(s)) == 4 and set(s) <= set('01689'):
            w = s[::-1].translate(str.maketrans('69', '96'))
            if w[0] != '0' and v - int(w) == d:
                found.add(s[1])
    return int(found.pop()) if len(found) == 1 else None
