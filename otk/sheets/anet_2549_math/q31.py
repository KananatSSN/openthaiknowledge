"""ข้อ 31 — −2 ≤ x ≤ 6.5 with x ≤ −1 or x ≥ 2: −2, −1, 2, 3, 4, 5, 6 add to 17.

3 is ``k``. ``check`` tests whole numbers."""
PARAMS = {'k': 3}
ANSWER = 17
VARIANTS = [{'k': 5}, {'k': 1}, {'k': 7}]


def solve(k):
    # x ≤ (1 − k)/2 or x ≥ (1 + k)/2, for an odd k
    return sum(range(-2, (1 - k) // 2 + 1)) + sum(range((1 + k) // 2, 7))


def check(k):
    return sum(x for x in range(-100, 101) if 2 * x * x - 9 * x - 26 <= 0 and abs(1 - 2 * x) >= k)
