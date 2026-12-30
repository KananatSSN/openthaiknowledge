"""ข้อ 1 — 1/7 = 0.142857…, and 37 = 6 · 6 + 1, so the digit is 1.

``check`` divides by hand; n is the 37."""
PARAMS = {'n': 37}
ANSWER = 1
VARIANTS = [{'n': 40}]


def solve(n=37):
    return int('142857'[(n - 1) % 6])


def check(n=37):
    r = 1
    for _ in range(n):
        r *= 10
        digit, r = divmod(r, 7)
    return digit

