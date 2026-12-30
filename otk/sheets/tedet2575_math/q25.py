"""ข้อ 25 — Three of ten digits: 120.

``check`` tests all codes; d is the number of digits that can be used."""
PARAMS = {'d': 10}
ANSWER = 120
VARIANTS = [{'d': 8}]


def solve(d=10):
    return d * (d - 1) * (d - 2) // 6


def check(d=10):
    return sum(int(s[0]) < int(s[1]) < int(s[2]) < d for s in (f'{n:03d}' for n in range(1000)))

