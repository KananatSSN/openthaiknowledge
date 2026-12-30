"""ข้อ 14 — 45 − 36 = 9 and 2 + 42 = 44. The answer is the pair (square, circle).

``check`` writes the numbers; n is the 7."""
PARAMS = {'n': 7}
ANSWER = (9, 44)
VARIANTS = [{'n': 6}]


def solve(n=7):
    return (51 - 6 * n, 7 * n - 5)


def check(n=7):
    s, c = 45, 2
    for _ in range(n - 1):
        s, c = s - 6, c + 7
    return (s, c)

