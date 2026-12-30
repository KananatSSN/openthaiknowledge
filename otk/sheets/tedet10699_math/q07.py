"""ข้อ 7 — 2⁹ = 512.

``check`` lets the bacteria split; m is the 512."""
PARAMS = {'m': 512}
ANSWER = 9
VARIANTS = [{'m': 2048}]


def solve(m=512):
    return m.bit_length() - 1


def check(m=512):
    n, days = 1, 0
    while n < m:
        n += n
        days += 1
    return days if n == m else None

