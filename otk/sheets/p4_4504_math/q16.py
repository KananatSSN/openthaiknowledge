"""ข้อ 16 — 85,000 + (6 × 60,800) = 449,800 baht (option 1). The answer is the value of that number sentence. ``check`` adds plot by plot."""

PARAMS = {'have': 85000, 'n': 6, 'p': 60800}
ANSWER = 449800
VARIANTS = [{'n': 4}, {'p': 72500}, {'have': 12000, 'n': 3, 'p': 45000}]


def solve(have=85000, n=6, p=60800):
    return have + n * p


def check(have=85000, n=6, p=60800):
    for _ in range(n):
        have += p
    return have
