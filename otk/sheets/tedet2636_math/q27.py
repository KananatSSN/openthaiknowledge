"""ข้อ 27 — A, B and C lie on a diagonal, so they make the magic sum.

``check`` fills the square; s is the smallest number 1 (the printed numbers move with it)."""
from itertools import permutations

PARAMS = {'s': 1}
ANSWER = 15
VARIANTS = [{'s': 2}]


def solve(s=1):
    return sum(range(s, s + 9)) // 3


def check(s=1):
    for p in permutations(range(s, s + 9)):
        if p[2] == s + 5 and p[3] == s + 2 and p[7] == s + 8:
            t = p[0] + p[1] + p[2]
            lines = ((3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))
            if all(sum(p[i] for i in w) == t for w in lines):
                return p[0] + p[4] + p[8]
    return None

