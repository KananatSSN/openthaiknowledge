"""ข้อ 24 — 101 = 1 + 5(n − 1) gives 21 terms, and 21(1 + 101)/2 = 1071.

``check`` adds the terms."""
PARAMS = {'first': 1, 'step': 5, 'last': 101}
ANSWER = 1071
VARIANTS = [{'last': 96}, {'first': 3, 'step': 7, 'last': 101}]


def solve(first=1, step=5, last=101):
    n = (last - first) // step + 1
    return n * (first + last) // 2


def check(first=1, step=5, last=101):
    return sum(range(first, last + 1, step))
