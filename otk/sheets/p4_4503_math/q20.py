"""ข้อ 20 — 1,152 + 3,840 = 4,992 sweets fill 208 bags of 24 (option 3).

The answer is the number of bags. ``check`` fills bag after bag."""

PARAMS = {'red': 1152, 'green': 3840, 'bag': 24}
ANSWER = 208
VARIANTS = [{'red': 1176}, {'bag': 32}, {'red': 150, 'green': 210, 'bag': 12}]


def solve(red=1152, green=3840, bag=24):
    q, r = divmod(red + green, bag)
    return q if r == 0 else (red + green) / bag


def check(red=1152, green=3840, bag=24):
    left, bags = red + green, 0
    while left >= bag:
        left -= bag
        bags += 1
    return bags
