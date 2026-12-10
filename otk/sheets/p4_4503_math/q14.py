"""ข้อ 14 — 23,515 + 48 × 280 = 36,955 baht (option 2).

The answer is the total. ``check`` adds bag by bag."""

PARAMS = {'have': 23515, 'n': 48, 'p': 280}
ANSWER = 36955
VARIANTS = [{'n': 52}, {'p': 300}, {'have': 10000, 'n': 25, 'p': 150}]


def solve(have=23515, n=48, p=280):
    return have + n * p


def check(have=23515, n=48, p=280):
    for _ in range(n):
        have += p
    return have
