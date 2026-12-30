"""ข้อ 16 — A = 0, then B = 9, and C is 8 because 9 is taken.

``check`` works from left to right; w names the letters that are added."""
from itertools import permutations

PARAMS = {'w': 'ABC'}
ANSWER = 17
VARIANTS = [{'w': 'AB'}]


def solve(w='ABC'):
    found = set()
    for a, b, c in permutations(range(10), 3):
        if 17108 + 10 * a < 17100 + b < 10091 + 1000 * c:
            found.add(sum({'A': a, 'B': b, 'C': c}[x] for x in w))
    return found.pop() if len(found) == 1 else None


def check(w='ABC'):
    a = max(x for x in range(10) if x <= 0)          # 17.1A8 < 17.10B allows no larger A
    b = next(x for x in range(9, -1, -1) if x > 8)
    c = next(x for x in range(10) if x > 7 and x not in (a, b))
    return sum(dict(A=a, B=b, C=c)[x] for x in w)

