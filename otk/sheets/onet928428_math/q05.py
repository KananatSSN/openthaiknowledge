"""ข้อ 5 — 144, 169, 196, 225, 256, 289: the tens digits 9 and 5 are odd.

``check`` looks at the last digits: the tens digit of a square is odd only when it ends in 6; last is the 17."""
PARAMS = {'last': 17}
ANSWER = 2
VARIANTS = [{'last': 26}]


def solve(last=17):
    return sum(n * n // 10 % 2 for n in range(12, last + 1))


def check(last=17):
    return sum(str(n)[-1] in '46' for n in range(12, last + 1))

