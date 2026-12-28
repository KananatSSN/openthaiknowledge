"""ข้อ 27 — N = 9²⁰²⁵ + 1 with an odd exponent ends in 9 + 1 → 0, so 2 and 10 divide it: all are right.

2025 is ``m``. The answer lists the true options. ``check`` multiplies the last digit out."""

PARAMS = {'m': 2025}
ANSWER = 'ก, ข, ค, ง'
VARIANTS = [{'m': 2024}, {'m': 7}, {'m': 100}]


def solve(m=2025):
    even = True                                  # odd + 1
    ten = m % 2 == 1                             # 9 ≡ −1 (mod 10)
    return ', '.join(k for k, t in zip('กขคง', (even, even, ten, even and ten)) if t)


def check(m=2025):
    digit = 1
    for _ in range(2 * m):
        digit = digit * 3 % 10
    digit = (digit + 1) % 10
    return 'ก, ข, ค, ง' if digit == 0 else 'ก, ข' if digit % 2 == 0 else ''
