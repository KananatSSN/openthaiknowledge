"""ข้อ 17 — 32 ÷ 4.

``check`` fills the train seat by seat; b lists the bars."""
PARAMS = {'b': (2, 6, 3, 4, 8)}
ANSWER = 8
VARIANTS = [{'b': (4, 6, 3, 2, 8)}]


def solve(b=(2, 6, 3, 4, 8)):
    return 32 // b[3]


def check(b=(2, 6, 3, 4, 8)):
    people = blocks = 0
    while people < 32:
        people += b[3]
        blocks += 1
    return blocks

