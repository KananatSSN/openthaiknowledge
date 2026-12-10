"""ข้อ 37 — score 2 = 2c − w with c right, w wrong (each wrong answer in 2 ways): (1, 0) 7 ways, (2, 2) 21·10·4 = 840, (3, 4)
35·16 = 560: 1407.

The answer is the number of ways. ``check`` tries every way to answer."""

PARAMS = {'n': 7, 'choices': 3, 'score': 2, 'pts': (2, -1)}
ANSWER = 1407
VARIANTS = [{'score': 0}, {'score': 5}, {'n': 5}]


def solve(n=7, choices=3, score=2, pts=(2, -1)):
    from math import comb
    total = 0
    for c in range(n + 1):
        for w in range(n - c + 1):
            if pts[0] * c + pts[1] * w == score:
                total += comb(n, c) * comb(n - c, w) * (choices - 1) ** w
    return total


def check(n=7, choices=3, score=2, pts=(2, -1)):
    from itertools import product
    total = 0
    for ans in product(range(choices + 1), repeat=n):       # 0 = blank, 1 = right, others wrong
        s = sum(0 if a == 0 else (pts[0] if a == 1 else pts[1]) for a in ans)
        total += s == score
    return total
