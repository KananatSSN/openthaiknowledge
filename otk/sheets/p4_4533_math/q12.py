"""ข้อ 12 — 3,535 kg in 15-kg bags fill 235 bags with 10 left over (option 2); the stem calls the leftover "ผล" but it is 10 kg.

The answer is (bags, left over). ``check`` fills bag after bag."""

PARAMS = {'total': 3535, 'bag': 15}
ANSWER = (235, 10)
VARIANTS = [{'total': 3600}, {'bag': 12}, {'total': 1000, 'bag': 7}]


def solve(total=3535, bag=15):
    return divmod(total, bag)


def check(total=3535, bag=15):
    left, k = total, 0
    while left >= bag:
        left -= bag
        k += 1
    return (k, left)
