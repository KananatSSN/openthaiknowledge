"""ข้อ 20 — 5 × 24 + 3 × 49 = 120 + 147 = 267 baht (option 1).

The answer is n1 × p1 + n2 × p2. ``check`` buys one item at a time."""

PARAMS = {'n1': 5, 'p1': 24, 'n2': 3, 'p2': 49}
ANSWER = 267
VARIANTS = [{'n1': 6}, {'p2': 55}, {'n1': 2, 'p1': 75, 'n2': 4, 'p2': 18}]


def solve(n1=5, p1=24, n2=3, p2=49):
    return n1 * p1 + n2 * p2


def check(n1=5, p1=24, n2=3, p2=49):
    t = 0
    for _ in range(n1):
        t += p1
    for _ in range(n2):
        t += p2
    return t
