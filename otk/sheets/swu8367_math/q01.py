"""ข้อ 1.1 — the factors of 51 are 1, 3, 17, 51; A = 4ᵐ + 1 other than B = 3 is 17, so m = 2 and 3² + 17 × 3 = 60.

The answer is 3ᵐ + 3A. ``check`` tries every m."""

PARAMS = {'n': 51, 'b': 3}
ANSWER = 60
VARIANTS = [{'n': 85, 'b': 5}, {'n': 65, 'b': 13}, {'n': 119, 'b': 7}]


def solve(n=51, b=3):
    divs = [d for d in range(1, n + 1) if n % d == 0 and d != b]
    sols = []
    for A in divs:
        m, p = 0, 1
        while p + 1 < A:
            p *= 4
            m += 1
        if p + 1 == A:
            sols.append((m, A))
    m, A = sols[0]
    return 3 ** m + A * b


def check(n=51, b=3):
    for m in range(0, 20):
        A = 4 ** m + 1
        if n % A == 0 and A != b:
            return 3 ** m + A * b
    return None
