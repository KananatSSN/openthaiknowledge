"""ข้อ 30 — 9/(5a) ends when a = 2^i 5^j times 1, 3 or 9: 17 + 12 + 7.

``check`` divides 63 by 35a for each a; n is the 150."""
PARAMS = {'n': 150}
ANSWER = 36
VARIANTS = [{'n': 60}]


def solve(n=150):
    s = [2 ** i * 5 ** j for i in range(9) for j in range(5)]
    return sum(k * x <= n for k in (1, 3, 9) for x in s)


def check(n=150):
    return sum(63 * 10 ** 40 % (35 * a) == 0 for a in range(1, n + 1))
