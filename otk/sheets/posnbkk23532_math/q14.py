"""ข้อ 14 — the AB and CD blocks (2 orders each) sit among 6 empty beds in 8·7 = 56 ways, 224 in all; A next to C happens only in
B A C D or D C A B, 7 positions each: 224 − 14 = 210.

The answer is the count for n beds. ``check`` tries every bed choice."""

PARAMS = {'n': 10}
ANSWER = 210
VARIANTS = [{'n': 6}, {'n': 8}, {'n': 12}]


def solve(n=10):
    return 4 * (n - 2) * (n - 3) - 2 * (n - 3)


def check(n=10):
    from itertools import permutations
    cnt = 0
    for a, b, c, d in permutations(range(n), 4):
        if abs(a - b) == 1 and abs(c - d) == 1 and abs(a - c) != 1:
            cnt += 1
    return cnt
