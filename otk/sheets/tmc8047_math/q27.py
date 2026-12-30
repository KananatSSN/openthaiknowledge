"""ข้อ 27 — 2556 = 2² · 3² · 71 has 18 positive divisors, and the negative ones count too: 36.

``check`` divides by every whole number; n is the 2556."""
PARAMS = {'n': 2556}
ANSWER = 36
VARIANTS = [{'n': 2555}]


def solve(n=2556):
    count, m, p = 1, n, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m, e = m // p, e + 1
        count, p = count * (e + 1), p + 1
    return 2 * count


def check(n=2556):
    return sum(x != 0 and n % x == 0 for x in range(-n, n + 1))

