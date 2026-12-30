"""ข้อ 14 — 2022! divided by the even numbers 2 · 4 ⋯ 2022 = 2¹⁰¹¹ · 1011!.

The answer is the option letter; ``check`` multiplies and compares all options; n is the 2021."""
from math import factorial

PARAMS = {'n': 2021}
ANSWER = 'B'
VARIANTS = [{'n': 2019}]


def options():
    k = 1011
    f = factorial
    return {'A': (f(2021), f(k - 1) * 2 ** k), 'B': (f(2022), f(k) * 2 ** k), 'C': (f(2021), f(k - 1) * f(k)),
            'D': (f(2021), f(k - 1) ** 2), 'E': (f(2022), f(k) ** 2)}


def solve(n=2021):
    # the odd numbers up to n number (n + 1)//2
    return 'B' if (n + 1) // 2 == 1011 else 'ไม่มี'


def check(n=2021):
    v = 1
    for d in range(1, n + 1, 2):
        v *= d
    return next((k for k, (a, b) in options().items() if a == v * b), 'ไม่มี')

