"""ข้อ 29 — 2⁷⁹ · 3²⁶ leaves 3 · 4 = 12.

``check`` computes the whole number; n is the power 27."""
PARAMS = {'n': 27}
ANSWER = 2
VARIANTS = [{'n': 28}]


def solve(n=27):
    return pow(2, (25 + 2 * n) % 4, 5) * pow(3, 26 % 4, 5) % 5


def check(n=27):
    return 2 ** 25 * 3 ** 26 * 4 ** n % 5

