"""ข้อ 11 — The exponent is 1/(2 · 3) + … + 1/(9 · 10) = 1/2 − 1/10 = 2/5, and 32^(2/5) = 4.

``check`` multiplies the nested roots; last is the last root index."""
PARAMS = {'last': 10}
ANSWER = 4
VARIANTS = [{'last': 5}]


def solve(last=10):
    return 32 ** (1 / 2 - 1 / last)


def check(last=10):
    out = 1
    for n in range(3, last + 1):
        out *= (32 ** (1 / (n - 1))) ** (1 / n)
    return round(out, 9)
