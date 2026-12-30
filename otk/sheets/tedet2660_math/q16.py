"""ข้อ 16 — The arrow is 7, so 7 + 4 + 4.

``check`` tries all ways to write the digits; p is the 7 of the pentagon."""
from itertools import permutations

PARAMS = {'p': 7}
ANSWER = 15
VARIANTS = [{'p': 9}]


def solve(p=7):
    flag = 4 - 3
    left = {1, 2, 5, 6, 7, 8} - {flag, 6, 8}
    arrow = next(v for v in left if sum(left) - v == p)
    return arrow + 4 + 3 + flag


def check(p=7):
    found = set()
    for heart, ring, five, three, arrow, flag in permutations((1, 2, 5, 6, 7, 8)):
        if heart + ring == 14 and ring > heart and five + three == p and five > three and arrow > 4 and 3 + flag == 4:
            found.add(arrow + 4 + 3 + flag)
    return found.pop() if len(found) == 1 else None

