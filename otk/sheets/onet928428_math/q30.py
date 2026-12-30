"""ข้อ 30 — The middle number is (10 + 18)/2 = 14 and every sum is 42: x = 42 − 14 − 8 = 20, y = 42 − 6 − 14 = 22.

``check`` searches the middle number and fills the table; right is the 18."""
PARAMS = {'right': 18}
ANSWER = 42
VARIANTS = [{'right': 20}]


def solve(right=18):
    m = (10 + right) // 2
    return (2 * m - 8) + (2 * m - 6)


def check(right=18):
    for m in range(1, 100):
        s = 10 + m + right
        x, y = s - m - 8, s - 6 - m
        c, g = s - x - 6, s - y - 8
        if min(x, y, c, g) > 0 and c + right + 8 == s and x + 10 + g == s and c + m + g == s:
            return x + y
