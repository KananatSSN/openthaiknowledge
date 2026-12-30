"""ข้อ 7 — 5⁵⁰/5 = 5⁴⁹.

``check`` counts the factors 5; the answer is the exponent, e is the 25."""
PARAMS = {'e': 25}
ANSWER = 49
VARIANTS = [{'e': 10}]


def solve(e=25):
    return 2 * e - 1


def check(e=25):
    n, count = 20 * 25 ** e // 100, 0
    while n % 5 == 0:
        n, count = n // 5, count + 1
    return count if n == 1 else None

