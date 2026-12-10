"""ข้อ 19 — 135 boxes of 12 pencils is 1,620, which fills 405 bags of 4 (option 4).

The answer is the number of bags. ``check`` fills bag after bag."""

PARAMS = {'boxes': 135, 'per': 12, 'bag': 4}
ANSWER = 405
VARIANTS = [{'boxes': 150}, {'bag': 6}, {'boxes': 48, 'per': 10, 'bag': 5}]


def solve(boxes=135, per=12, bag=4):
    q, r = divmod(boxes * per, bag)
    return q if r == 0 else boxes * per / bag


def check(boxes=135, per=12, bag=4):
    left, bags = boxes * per, 0
    while left >= bag:
        left -= bag
        bags += 1
    return bags
