"""ข้อ 15 — x = 3 + 9 + 27 + 81 = 120 = 2³ · 3 · 5, so the largest prime is 5.

``check`` multiplies the powers and counts the factors 3; last is the 4."""
PARAMS = {'last': 4}
ANSWER = 5
VARIANTS = [{'last': 3}]


def solve(last=4):
    x, p = (3 ** (last + 1) - 3) // 2, 2
    while x > 1:
        if x % p == 0:
            x //= p
        else:
            p += 1
    return p


def check(last=4):
    n, x = 1, 0
    for k in range(1, last + 1):
        n *= 3 ** 3 ** k
    while n > 1:
        n, x = n // 3, x + 1
    return max(p for p in range(2, x + 1) if x % p == 0 and all(p % d for d in range(2, p)))

