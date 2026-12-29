"""ข้อ 8 — r⁴ = 5184/4 = 1296 and r = 6, so days 2 to 4 have 24, 144 and 864 people, with mean 344.

``check`` tries whole ratios."""

PARAMS = {'first': 4, 'fifth': 5184}
ANSWER = 344
VARIANTS = [{'first': 3, 'fifth': 1875}, {'first': 2, 'fifth': 512}, {'first': 5, 'fifth': 405}]


def solve(first=4, fifth=5184):
    middle = (first * fifth) ** 0.5              # day 3
    r = (middle / first) ** 0.5
    return (middle / r + middle + middle * r) / 3


def check(first=4, fifth=5184):
    for r in range(2, 100):
        days = [first * r ** k for k in range(5)]
        if days[-1] == fifth:
            return sum(days[1:4]) / 3
