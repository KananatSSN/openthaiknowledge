"""ข้อ 22 — D 1,124, B 1,108, A 1,104.

``check`` compares A with each other athlete; a is A's second jump in centimetres."""
PARAMS = {'a': 548}
ANSWER = 3
VARIANTS = [{'a': 553}]


def solve(a=548):
    total = [556 + a, 553 + 555, 546 + 535, 567 + 557, 555 + 543]
    return sorted(total, reverse=True).index(total[0]) + 1


def check(a=548):
    others = ((553, 555), (546, 535), (567, 557), (555, 543))
    return 1 + sum((x - 556) + (y - a) > 0 for x, y in others)

