"""ข้อ 5 — 773,216 to the nearest ten thousand is 770,000 (option 3).

The answer is n rounded half up to the place p. ``check`` looks at the next digit down."""

PARAMS = {'n': 773216, 'p': 10000}
ANSWER = 770000
VARIANTS = [{'n': 776216}, {'p': 1000}, {'n': 45499, 'p': 100}]


def solve(n=773216, p=10000):
    return (n + p // 2) // p * p


def check(n=773216, p=10000):
    down = n - n % p
    return down + p if n // (p // 10) % 10 >= 5 else down
