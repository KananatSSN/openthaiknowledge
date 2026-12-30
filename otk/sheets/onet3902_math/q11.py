"""ข้อ 11 — Only ก is right: 2400 and 2200; the difference is 200, and 2400 is 20 % more than 2000. The answer is the option number.

``check`` counts the right statements; d is the value of December."""
PARAMS = {'d': 1200}
ANSWER = 1
VARIANTS = [{'d': 1300}]


def solve(d=1200):
    return 1 + (1400 - d == 100)


def check(d=1200):
    v = [1400, 1300, 2000, 2400, 2200, d]
    top = v.index(max(v))
    n = sum((sum(x > 2000 for x in v) == 2, abs(v[0] - v[-1]) == 100, (v[top] - v[top - 1]) * 100 == 4 * v[top - 1]))
    return n or 4

