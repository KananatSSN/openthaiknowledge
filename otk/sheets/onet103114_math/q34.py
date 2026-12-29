"""ข้อ 34 — The nth term is 2ⁿ − √(4n + 1); the 12th is 4,096 − √49 = 4,089.

``check`` continues both parts step by step."""
import math

PARAMS = {'n': 12}
ANSWER = 4089
VARIANTS = [{'n': 6}, {'n': 2}, {'n': 20}]


def solve(n=12):
    return 2 ** n - math.sqrt(4 * n + 1)


def check(n=12):
    power, inside = 2, 5
    for _ in range(n - 1):
        power, inside = 2 * power, inside + 4
    return power - inside ** 0.5
