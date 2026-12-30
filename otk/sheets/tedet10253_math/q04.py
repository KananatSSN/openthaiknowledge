"""ข้อ 4 — 19 − 14 = 5. The answer is the option number.

``check`` adds what stays; o lists the numbers of sides."""
PARAMS = {'o': [4, 3, 3, 5, 4]}
ANSWER = 4
VARIANTS = [{'o': [3, 3, 5, 4, 4]}]


def solve(o=[4, 3, 3, 5, 4]):
    assert o.count(sum(o) - 14) == 1
    return o.index(sum(o) - 14) + 1


def check(o=[4, 3, 3, 5, 4]):
    return next(k for k in range(1, 6) if sum(x for j, x in enumerate(o, 1) if j != k) == 14)

