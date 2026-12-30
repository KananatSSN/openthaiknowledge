"""ข้อ 17 — 2⁶.

``check`` halves the paper; n is the number after B."""
PARAMS = {'n': 7}
ANSWER = 64
VARIANTS = [{'n': 6}]


def solve(n=7):
    return 2 ** (n - 1)


def check(n=7):
    sheet, parts = 1, 1
    while sheet < n:
        sheet, parts = sheet + 1, 2 * parts
    return parts

