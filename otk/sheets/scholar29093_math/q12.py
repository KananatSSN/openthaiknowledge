"""ข้อ 12 — S_k = (pᵏ − p²ᵏ⁺¹)/(1 − p), so the total is (1/(1 − p) − p/(1 − p²))/(1 − p) = 27/16.

``check`` adds the terms."""
PARAMS = {'p': 1 / 3}
ANSWER = 27 / 16
VARIANTS = [{'p': 0.5}]


def solve(p=1 / 3):
    return (1 / (1 - p) - p / (1 - p * p)) / (1 - p)


def check(p=1 / 3):
    return sum(p ** i for k in range(80) for i in range(k, 2 * k + 1))
