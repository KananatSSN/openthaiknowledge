"""ข้อ 6 — The terms are (√3/2)(1, 1, −1, 1, −1, …, 1): those from n = 1 to 2025 add to √3/2, and n = 0 adds another √3/2. S² = 3. The key has 0.75, the sum without n = 0.

``check`` reduces 2ⁿ modulo 6 term by term."""
PARAMS = {'last': 2025}
ANSWER = 3
VARIANTS = [{'last': 2024}]


def solve(last=2025):
    return 0.75 * (1 + last % 2) ** 2


def check(last=2025):
    halves = {0: 0, 1: 1, 2: 1, 3: 0, 4: -1, 5: -1}     # sin(kπ/3) in units of √3/2
    s = sum(halves[pow(2, n, 6)] for n in range(last + 1))
    return s * s * 3 / 4
