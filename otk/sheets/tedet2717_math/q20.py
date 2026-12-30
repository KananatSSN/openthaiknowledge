"""ข้อ 20 — 33 groups of 4, then 2 more.

``check`` lays the marbles; n is the number of marbles."""
PARAMS = {'n': 202}
ANSWER = 134
VARIANTS = [{'n': 200}]


def solve(n=202):
    return n // 6 * 4 + max(0, n % 6 - 2)


def check(n=202):
    return ('oo####' * n)[:n].count('#')

