"""ข้อ 15 — Done at 11:10.

``check`` folds bird by bird; n is the number of birds."""
PARAMS = {'n': 10}
ANSWER = 21
VARIANTS = [{'n': 12}]


def solve(n=10):
    t = 10 * 60 + 20 + n * 20 // 4
    return t // 60 + t % 60


def check(n=10):
    h, m = 10, 20
    for _ in range(n):
        m += 5
        if m == 60:
            h, m = h + 1, 0
    return h + m

