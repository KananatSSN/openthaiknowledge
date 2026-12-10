"""ข้อ 17 — 180 people bought something. Counting singles once, pairs twice and triples three times, the three
totals add to 255 = only1 + 2·only2 + 3·13 while only1 + only2 + 13 = 180, so only2 = 255 − 180 − 26 = 49.

The answer is how many bought exactly two kinds. ``check`` tries every size of the exactly-two group."""

PARAMS = {'total': 300, 'sizes': (38, 155, 62), 'all3': 13, 'none': 120}
ANSWER = 49
VARIANTS = [{'none': 100}, {'sizes': (60, 70, 80), 'all3': 10, 'none': 150}, {'all3': 5}]


def solve(total=300, sizes=(38, 155, 62), all3=13, none=120):
    return sum(sizes) - (total - none) - 2 * all3


def check(total=300, sizes=(38, 155, 62), all3=13, none=120):
    union = total - none
    fits = [two for two in range(0, union + 1)
            if (union - two - all3) + 2 * two + 3 * all3 == sum(sizes) and union - two - all3 >= 0]
    return fits[0] if len(fits) == 1 else None
