"""ข้อ 7 — The last four digits 5960 are divisible by 8 but not by 16, so k = 3.

``check`` divides the whole number; last is the 60."""
PARAMS = {'last': 60}
ANSWER = 3
VARIANTS = [{'last': 56}]


def solve(last=60):
    # 10⁶ is divisible by 2⁶
    n, k = (last - 2) * 10 ** 4 + (last - 1) * 100 + last, 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def check(last=60):
    n, k = int(''.join(str(v) for v in range(25, last + 1))), 0
    while n % 2 ** (k + 1) == 0:
        k += 1
    return k
