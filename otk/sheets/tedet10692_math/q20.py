"""ข้อ 20 — 4⁷ · 5¹² = 4 · 10¹².

``check`` counts the digits; k is the power 7 of 4."""
PARAMS = {'k': 7}
ANSWER = 9
VARIANTS = [{'k': 9}]


def solve(k=7):
    zeros = min(2 * k, 12)
    head = 2 ** (2 * k - zeros) * 5 ** (12 - zeros)
    return zeros + len(str(head)) - sum(int(d) for d in str(head))


def check(k=7):
    v = 4 ** k * 5 ** 12
    n = total = 0
    while v:
        v, d = divmod(v, 10)
        n += 1
        total += d
    return n - total

