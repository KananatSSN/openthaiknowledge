"""ข้อ 11 — E = A + 6 gives 2 and 8; then C = 6, F = 9 and B, D are 4 and 7.

``check`` gives the digits to the letters in every way; b tells whether B < D."""
from itertools import permutations

PARAMS = {'b': True}
ANSWER = 246
VARIANTS = [{'b': False}]


def solve(b=True):
    found = {100 * a1 + 10 * b1 + c1 for a1, b1, c1, d1, e1, f1 in permutations((2, 4, 6, 7, 8, 9)) if (b1 < d1) == b and 100 * a1 + 10 * b1 + c1 + 503 + 10 * d1 == 100 * e1 + 10 + f1}
    return found.pop() if len(found) == 1 else None


def check(b=True):
    digits = {2, 4, 6, 7, 8, 9}
    for x in range(111, 1000):
        for d in digits:
            total = x + 503 + 10 * d
            used = str(x) + str(d) + str(total)[0] + str(total)[2:]
            if total < 1000 and total // 10 % 10 == 1 and {int(c) for c in used} == digits and (x // 10 % 10 < d) == b:
                return x

