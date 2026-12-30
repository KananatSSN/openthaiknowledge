"""ข้อ 23 — 5 begin with 3 and 10 with 4.

``check`` tests all numbers; a is the 3,500."""
PARAMS = {'a': 3500}
ANSWER = 15
VARIANTS = [{'a': 3700}]


def solve(a=3500):
    return sum(a < 1001 * k + 100 * b + 10 * (9 - b) < 5000 for k in range(1, 10) for b in range(10))


def check(a=3500):
    return sum(str(v)[0] == str(v)[3] and int(str(v)[1]) + int(str(v)[2]) == 9 for v in range(a + 1, 5000))

