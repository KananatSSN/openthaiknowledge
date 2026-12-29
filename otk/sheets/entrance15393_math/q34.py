"""ข้อ 34 — 25 odd numbers and the even multiples 14, 28, 42, 56: 29 of 50.

``check`` counts them."""
PARAMS = {'top': 59}
ANSWER = 0.58
VARIANTS = [{'top': 39}]


def solve(top=59):
    n = top - 9
    return (n // 2 + top // 14) / n


def check(top=59):
    return sum(k % 7 == 0 or k % 2 == 1 for k in range(10, top + 1)) / (top - 9)
