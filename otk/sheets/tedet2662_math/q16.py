"""ข้อ 16 — 1,317 − 640.

``check`` counts up from each number; n is the 8 steps."""
PARAMS = {'n': 8}
ANSWER = 677
VARIANTS = [{'n': 7}]


def solve(n=8):
    return 1317 - 80 * n


def check(n=8):
    def count(v):
        for _ in range(n):
            v += 80
        return v
    return next(v for v in range(100, 1000) if count(v) == 1317)

