"""ข้อ 7 — 357 + 263.

``check`` counts metres and centimetres apart; c is the 57 cm."""
PARAMS = {'c': 57}
ANSWER = 620
VARIANTS = [{'c': 21}]


def solve(c=57):
    return 3 * 100 + c + 263


def check(c=57):
    metres, rest = 3 + 2, c + 63
    metres, rest = metres + rest // 100, rest % 100
    return int(f'{metres}{rest:02d}')

