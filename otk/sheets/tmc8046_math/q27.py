"""ข้อ 27 — 2013 = 3 · 11 · 61 has 8 positive divisors, and the negative ones count too: 16.

``check`` divides by every whole number; n is the 2013."""
PARAMS = {'n': 2013}
ANSWER = 16
VARIANTS = [{'n': 2012}]


def solve(n=2013):
    count, m, p = 1, n, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m, e = m // p, e + 1
        count, p = count * (e + 1), p + 1
    return 2 * count


def check(n=2013):
    return sum(x != 0 and n % x == 0 for x in range(-n, n + 1))

