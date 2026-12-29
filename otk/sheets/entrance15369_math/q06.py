"""ข้อ 6 — 900 baht of 2536 is worth 1,000 of 2535, which is 1,080 of 2537.

``check`` tries whole amounts."""
PARAMS = {'pay': 900, 'i36': 90, 'i37': 108}
ANSWER = 1080
VARIANTS = [{'pay': 1200}, {'i37': 99}]


def solve(pay=900, i36=90, i37=108):
    return pay * i37 / i36


def check(pay=900, i36=90, i37=108):
    return next(p for p in range(1, 10000) if p * i36 == pay * i37)
