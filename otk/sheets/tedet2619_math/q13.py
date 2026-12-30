"""ข้อ 13 — 9 + 6.

``check`` goes back for each child; n is the four marbles."""
PARAMS = {'n': 4}
ANSWER = 15
VARIANTS = [{'n': 3}]


def solve(n=4):
    return 13 + 10 - 2 * n


def check(n=4):
    before = {k: v - n for k, v in {'Rose': 9, 'Jennie': 13, 'Lisa': 11, 'Jisoo': 10}.items()}
    return before['Jennie'] + before['Jisoo']

