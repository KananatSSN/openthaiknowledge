"""ข้อ 16 — E sits two places to the right of C and B two places to the left of F; D is opposite A and next to F. So B is on the right of E.

``check`` tests all seatings; who is the person asked about."""
from itertools import permutations

PARAMS = {'who': 'E'}
ANSWER = 'B'
VARIANTS = [{'who': 'C'}]


def solve(who='E'):
    # places counted to the right from A = 0: D = 3, F = 4, B = 2, then C = 5 and E = 1
    place = {'A': 0, 'D': 3, 'F': 4, 'B': 2, 'C': 5, 'E': 1}
    return next(p for p in place if place[p] == (place[who] + 1) % 6)


def check(who='E'):
    out = set()
    for rest in permutations('BCDEF'):
        s = 'A' + ''.join(rest)
        at = s.index

        def right(p):
            return s[(at(p) + 1) % 6]
        if s[3] != 'D' or 'F' in (s[1], s[5]):
            continue
        left_of_e, right_of_b = s[at('E') - 1], right('B')
        if (at(left_of_e) - at('C')) % 6 in (1, 5) and (at(right_of_b) - at('F')) % 6 in (1, 5):
            out.add(right(who))
    return out.pop() if len(out) == 1 else None

