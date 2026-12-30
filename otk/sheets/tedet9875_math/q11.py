"""ข้อ 11 — The last digit of 7¹⁰⁰.

``check`` multiplies last digits; n is the number of factors."""
PARAMS = {'n': 100}
ANSWER = 1
VARIANTS = [{'n': 101}]


def solve(n=100):
    return 7 ** n % 10


def check(n=100):
    d = 1
    for _ in range(n):
        d = d * 7 % 10
    return d

