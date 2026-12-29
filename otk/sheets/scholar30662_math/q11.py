"""ข้อ 11 — The sum is 1/((1 − q)(1 − pq)) = 1/((2/3)(3/4)) = 2.

``check`` adds many terms."""
PARAMS = {'p': 0.75}
ANSWER = 2
VARIANTS = [{'p': 0.5}]


def solve(p=0.75):
    return 1 / ((1 - 1 / 3) * (1 - p / 3))


def check(p=0.75):
    total, inner = 0, 0
    for n in range(100):
        inner += p ** n
        total += inner / 3 ** n
    return total
