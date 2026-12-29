"""ข้อ 5 — Multiply top and bottom by a^(1/3): (a² − 1)/(a + 1) = a − 1 = √5.

``check`` evaluates the powers."""
import math

PARAMS = {'whole': 1, 'root': 5}
ANSWER = math.sqrt(5)
VARIANTS = [{'whole': 2}, {'root': 7}, {'whole': 4, 'root': 3}]


def solve(whole=1, root=5):
    return whole + math.sqrt(root) - 1


def check(whole=1, root=5):
    a = whole + math.sqrt(root)
    return (a ** (5 / 3) - a ** (-1 / 3)) / (a ** (2 / 3) + a ** (-1 / 3))
