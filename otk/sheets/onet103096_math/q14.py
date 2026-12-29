"""ข้อ 14 — C lies inside A and inside B, holds 4 and does not hold 5: all 4 statements are right.

``c_in`` is the region with C in it and ``five_in_c`` tells where 5 is. ``check`` tests a set drawn in the diagram."""

PARAMS = {'c_in': 'A ∩ B', 'five_in_c': False}
ANSWER = 4
VARIANTS = [{'five_in_c': True}, {'c_in': 'A'}, {'c_in': 'B', 'five_in_c': True}]


def solve(c_in='A ∩ B', five_in_c=False):
    return ('A' in c_in) + ('B' in c_in) + 1 + (not five_in_c)


def check(c_in='A ∩ B', five_in_c=False):
    C = {4} | ({5} if five_in_c else set())
    C |= {'A ∩ B': {6}, 'A': {1, 6}, 'B': {4.5, 6}}[c_in]           # members the circle may hold
    return sum((all(x == int(x) for x in C), all(x > 3 for x in C), 4 in C, 5 not in C))
