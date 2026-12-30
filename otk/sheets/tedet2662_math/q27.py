"""ข้อ 27 — Each sheet is 20 cm, so 200 − 18.

``check`` joins the sheets one by one; n is the 10 sheets."""
PARAMS = {'n': 10}
ANSWER = 182
VARIANTS = [{'n': 8}]


def solve(n=10):
    sheet = (56 + 2 * 2) // 3
    return n * sheet - 2 * (n - 1)


def check(n=10):
    sheet = next(s for s in range(3, 60) if s + s - 2 + s - 2 == 56)
    long = sheet
    for _ in range(n - 1):
        long += sheet - 2
    return long

