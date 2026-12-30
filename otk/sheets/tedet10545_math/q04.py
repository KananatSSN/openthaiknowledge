"""ข้อ 4 — 11:01, 11:11, 11:22, 11:33, 11:44 and 11:55.

``check`` goes through the factors and the multiples apart; h is the hour."""
PARAMS = {'h': 11}
ANSWER = 6
VARIANTS = [{'h': 9}]


def solve(h=11):
    return sum(m % h == 0 or h % m == 0 for m in range(1, 60))


def check(h=11):
    return len({d for d in range(1, h + 1) if h % d == 0} | set(range(h, 60, h)))

