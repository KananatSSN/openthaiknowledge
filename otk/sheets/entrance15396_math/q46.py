"""ข้อ 46 — They hold 40 of the 1,000 tickets, so p = 0.96.

``check`` counts the winning numbers that miss all four."""
PARAMS = {'last': 15}
ANSWER = 960
VARIANTS = [{'last': 25}]


def solve(last=15):
    return 1000 - (6 + 7 + 12 + last)


def check(last=15):
    held, n = set(), 0
    for k in (6, 7, 12, last):
        held |= set(range(n, n + k))
        n += k
    return sum(t not in held for t in range(1000)) / 1000 * 1000
