"""ข้อ 34 — on [2n, 2n + 2] the area is (n + 1/2) + (n + 1), and Σ(2n + 3/2) for n = 0, …, 9 is 90 + 15.

``check`` adds the values at the middle of short steps."""
PARAMS = {'last': 9}
ANSWER = 105
VARIANTS = [{'last': 4}, {'last': 14}]


def solve(last=9):
    return last * (last + 1) + 1.5 * (last + 1)


def check(last=9):
    total = 0
    for i in range(20 * (last + 1)):
        x = (i + 0.5) / 10
        n = int(x // 2)
        total += (x - n if x <= 2 * n + 1 else n + 1) / 10
    return total
