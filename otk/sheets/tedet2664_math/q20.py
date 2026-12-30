"""ข้อ 20 — 48 ÷ 8.

``check`` lays the squares in rows; n is the 12 squares."""
PARAMS = {'n': 12}
ANSWER = 6
VARIANTS = [{'n': 20}]


def solve(n=12):
    return n * 4 // 8


def check(n=12):
    row = 8 // 2
    wide = 0
    while n > 0:
        n -= row
        wide += 2
    return wide if n == 0 else None

