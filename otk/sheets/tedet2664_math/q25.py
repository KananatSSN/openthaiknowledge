"""ข้อ 25 — 36 ÷ 9.

``check`` tries the distances; n is the 8 pictures."""
PARAMS = {'n': 8}
ANSWER = 4
VARIANTS = [{'n': 5}]


def solve(n=8):
    return (100 - 8 * n) // (n + 1)


def check(n=8):
    found = None
    for gap in range(1, 100):
        at = 0
        for _ in range(n):
            at += gap + 8
        if at + gap <= 100:
            found = gap
    return found

