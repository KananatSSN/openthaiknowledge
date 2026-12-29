"""ข้อ 39 — Place 25·11/100 = 2.75: 12 + 0.75·8 = 18.

``check`` weighs the two neighbouring scores."""
PARAMS = {'k': 25}
ANSWER = 18
VARIANTS = [{'k': 50}]
DATA = (8, 12, 20, 20, 21, 25, 27, 27, 27, 30)


def solve(k=25):
    whole, part = divmod(k * 11, 100)
    return DATA[whole - 1] + part / 100 * (DATA[whole] - DATA[whole - 1])


def check(k=25):
    place = k * (len(DATA) + 1) / 100
    return sum(x * max(0.0, 1 - abs(place - i)) for i, x in enumerate(DATA, 1))
