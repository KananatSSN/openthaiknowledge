"""ข้อ 11 — 1500 − 1300 = 200; four months below 2000; 2300 is 15 % more than 2000: all three are right. The answer is the option number.

``check`` counts the right statements; a is the value of April."""
PARAMS = {'a': 2300}
ANSWER = 4
VARIANTS = [{'a': 2400}]


def solve(a=2300):
    return 1 + 2 + (a * 100 == 2000 * 115)


def check(a=2300):
    v = [1500, 1400, 2000, a, 1800, 1300]
    top = v.index(max(v))
    ok = (abs(v[0] - v[-1]) == 200, sum(x < 2000 for x in v) == 4, (v[top] - v[top - 1]) / v[top - 1] == 0.15)
    return 1 + sum(ok)

