"""ข้อ 30 — Six for each of the twenty.

``check`` follows every microbe; n is the number at the start."""
PARAMS = {'n': 20}
ANSWER = 120
VARIANTS = [{'n': 15}]


def solve(n=20):
    one, two, three = n, 0, 0
    for _ in range(6):
        one, two, three = three, one, two + three
    return one + two + three


def check(n=20):
    size = [1] * n
    for _ in range(6):
        grown = [x + 1 for x in size]
        size = [y for x in grown for y in ([1, 3] if x == 4 else [x])]
    return len(size)
