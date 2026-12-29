"""ข้อ 27 — 12 + 11 + … + (13 − n) = 0 when 13n = n(n + 1)/2: n = 25.

``check`` adds the exponents one by one."""
PARAMS = {'first': 12}                          # the first exponent is first/3
ANSWER = 25
VARIANTS = [{'first': 7}]


def solve(first=12):
    return 2 * first + 1


def check(first=12):
    s, n = first, 1
    while s:
        s += first - n
        n += 1
    return n
