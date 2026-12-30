"""ข้อ 4 — Six full bottles.

``check`` fills bottle after bottle; b is the bottle in ml."""
PARAMS = {'b': 800}
ANSWER = 300
VARIANTS = [{'b': 750}]


def solve(b=800):
    return 5300 // b * 50


def check(b=800):
    left, money = 5300, 0
    while left >= b:
        left, money = left - b, money + 50
    return money

