"""ข้อ 5 — With u = √x + 1, f(u) = 27/(u − 1)² and f′(u) = −54/(u − 1)³: −2 + 54 = 52.

``check`` takes difference quotients."""
PARAMS = {'k': 27}
ANSWER = 52
VARIANTS = [{'k': 54}]
TOL = 1e-6


def solve(k=27):
    return -2 * k / 27 + 2 * k


def check(k=27):
    def f(u):
        x = (u - 1) ** 2
        return k / x
    h = 1e-5
    return (f(4 + h) - f(4 - h)) / 2 / h - (f(2 + h) - f(2 - h)) / 2 / h
