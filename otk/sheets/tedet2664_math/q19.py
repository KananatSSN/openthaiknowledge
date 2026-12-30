"""ข้อ 19 — Of 32, 40 and 48 only 48 − 3 = 45 ends in 5.

``check`` lists the numbers 3 more than a multiple of 5; b is the 49."""
PARAMS = {'b': 49}
ANSWER = 48
VARIANTS = [{'b': 89}]


def solve(b=49):
    return max(v for v in range(31, b) if v % 8 == 0 and (v - 3) % 5 == 0)


def check(b=49):
    return max(set(range(33, b, 5)) & set(range(0, b, 8)))

