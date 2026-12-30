"""ข้อ 23 — 552⁵⁰, and the last digits of the powers of 2 repeat in fours.

``check`` keeps only the last digit; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 4
VARIANTS = [{'n': 99}]


def solve(n=100):
    return pow(24, (n + 1) // 2, 10) * pow(23, n // 2, 10) % 10


def check(n=100):
    last = 1
    for k in range(n):
        last = last * (4 if k % 2 == 0 else 3) % 10
    return last

