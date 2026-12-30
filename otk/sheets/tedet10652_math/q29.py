"""ข้อ 29 — 11 + 9 + 8 + 7 + 6.

``check`` lets the clock run; h is the last hour."""
PARAMS = {'h': 9}
ANSWER = 41
VARIANTS = [{'h': 8}]


def solve(h=9):
    return sum(59 // k for k in range(5, h + 1))


def check(h=9):
    count = 0
    for t in range(5 * 60 + 1, 60 * h + 60):
        a, b = t // 60, t % 60
        count += b != 0 and b % a == 0
    return count

