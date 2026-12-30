"""ข้อ 14 — 36 + 6 + 6 + 1.

``check`` tests all numbers; m is the 1232."""
PARAMS = {'m': 1232}
ANSWER = 49
VARIANTS = [{'m': 1326}]


def solve(m=1232):
    n = 0
    digits = [int(ch) for ch in str(m)]
    for k, d in enumerate(digits):
        n += (d - 1) * 6 ** (3 - k)
    return n


def check(m=1232):
    return sum(set(str(v)) <= set('123456') for v in range(1111, m))

