"""ข้อ 18 — 2,000 + 15n < 40n gives n > 80, so at least 81 times.

``check`` counts up."""

PARAMS = {'fee': 2000, 'member': 15, 'guest': 40}
ANSWER = 81
VARIANTS = [{'fee': 1500}, {'guest': 50}, {'fee': 1000, 'member': 20, 'guest': 55}]


def solve(fee=2000, member=15, guest=40):
    return fee // (guest - member) + 1


def check(fee=2000, member=15, guest=40):
    n = 1
    while not fee + member * n < guest * n:
        n += 1
    return n
