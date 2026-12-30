"""ข้อ 1 — 1,050 + 350 − 755.

``check`` tries the balance; e is the balance at the end."""
PARAMS = {'e': 1050}
ANSWER = 645
VARIANTS = [{'e': 1150}]


def solve(e=1050):
    return e + 350 - 240 - 215 - 300


def check(e=1050):
    return next(b for b in range(9999) if b + 300 + 215 + 240 - 350 == e)

