"""ข้อ 34 — 12.25/1.4.

``check`` tries whole satang."""
PARAMS = {'price': 12.25, 'index': 140}
ANSWER = 8.75
VARIANTS = [{'index': 125}, {'price': 14}]


def solve(price=12.25, index=140):
    return price * 100 / index


def check(price=12.25, index=140):
    return next(k / 100 for k in range(1, 5000) if k * index == round(price * 100) * 100)
