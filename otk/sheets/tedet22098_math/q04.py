"""ข้อ 4 — 20150 ÷ 31000.

``check`` adds one per cent after another; s is the selling price."""
PARAMS = {'s': 51150}
ANSWER = 65
VARIANTS = [{'s': 46500}]


def solve(s=51150):
    return (s - 31000) * 100 // 31000


def check(s=51150):
    price, p = 31000, 0
    while price < s:
        price += 310
        p += 1
    return p if price == s else None

