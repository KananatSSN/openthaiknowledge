"""ข้อ 34 — 12, 15, …, 198 are 63 numbers and 21, 42, …, 189 are 9 of them.

``check`` lists them."""
PARAMS = {'top': 200}
ANSWER = 1 / 7
VARIANTS = [{'top': 100}]


def solve(top=200):
    return ((top - 1) // 21) / ((top - 1) // 3 - 3)


def check(top=200):
    v = [n for n in range(11, top) if n % 3 == 0]
    return sum(n % 7 == 0 for n in v) / len(v)
