"""ข้อ 36 — 1/((n + 1)√n + n√(n + 1)) = 1/√n − 1/√(n + 1), so the sum telescopes to 1/√1 − 1/√2024: n − m = 2023.

The answer is n − m. ``last`` is the last n in the sum. ``check`` adds the terms and reads n from the total."""

PARAMS = {'last': 2023}
ANSWER = 2023
VARIANTS = [{'last': 99}, {'last': 10}, {'last': 500}]


def solve(last=2023):
    return (last + 1) - 1


def check(last=2023):
    import math
    S = sum(1 / ((k + 1) * math.sqrt(k) + k * math.sqrt(k + 1)) for k in range(1, last + 1))
    n = round(1 / (1 - S) ** 2)
    return n - 1
