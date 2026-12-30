"""ข้อ 21 — Master's degree 28 %; 67 − 28 = 39 % of 200 are 78.

``check`` counts the teachers; n is the 200."""
PARAMS = {'n': 200}
ANSWER = 78
VARIANTS = [{'n': 300}]


def solve(n=200):
    return n * 39 // 100


def check(n=200):
    b, d = n * 67 // 100, n * 5 // 100
    return b - (n - b - d)

