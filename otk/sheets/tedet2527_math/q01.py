"""ข้อ 1 — 75 · 10⁹.

``check`` multiplies and counts the digits; k is the exponent 11."""
PARAMS = {'k': 11}
ANSWER = 11
VARIANTS = [{'k': 13}]


def solve(k=11):
    return len(str(2 ** 9 * 3 * 5 ** k))


def check(k=11):
    v, digits = 2 ** 9 * 3 * 5 ** k, 0
    while v:
        v //= 10
        digits += 1
    return digits

