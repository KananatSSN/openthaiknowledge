"""ข้อ 16 — 144 − 40.

``check`` puts up photo by photo; n is the number of photos."""
PARAMS = {'n': 9}
ANSWER = 104
VARIANTS = [{'n': 7}]


def solve(n=9):
    return 16 * n - 5 * (n - 1)


def check(n=9):
    end = 16
    for _ in range(n - 1):
        end = end - 5 + 16
    return end

