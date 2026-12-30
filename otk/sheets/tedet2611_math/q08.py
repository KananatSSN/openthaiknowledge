"""ข้อ 8 — 1 + 5 + 13.

``check`` sorts the cards into the circles; b is the 30."""
PARAMS = {'b': 30}
ANSWER = 19
VARIANTS = [{'b': 40}]


def solve(b=30):
    return sum(v for v in (1, 4, 5, 8, 13, 18, 24, 35, 51, 65) if v % 2 and v < b)


def check(b=30):
    cards = {1, 4, 5, 8, 13, 18, 24, 35, 51, 65}
    odd = {v for v in cards if str(v)[-1] in '13579'}
    small = {v for v in cards if v in range(b)}
    return sum(odd & small)

