"""ข้อ 23 — The sum is the 17th number less 1. The answer is the option number.

``check`` adds the 15 numbers; o lists the options."""
PARAMS = {'o': (1032, 1486, 1596, 1621, 1773)}
ANSWER = 3
VARIANTS = [{'o': (1032, 1596, 1486, 1621, 1773)}]


def solve(o=(1032, 1486, 1596, 1621, 1773)):
    a, b = 1, 1
    for _ in range(16):
        a, b = b, a + b
    return o.index(a - 1) + 1


def check(o=(1032, 1486, 1596, 1621, 1773)):
    f = [1, 1]
    while len(f) < 15:
        f.append(f[-1] + f[-2])
    return o.index(sum(f)) + 1

