"""ข้อ 16 — n¹⁵⁰ < 3³²⁵ means n⁶ < 3¹³ = 1,594,323: n = 10.

The answer is the largest n. ``solve`` reduces the exponents; ``check`` compares the full powers."""

PARAMS = {'e': 150, 'f': 325, 'b': 3}
ANSWER = 10
VARIANTS = [{'f': 300}, {'b': 2}, {'e': 100}]


def solve(e=150, f=325, b=3):
    from math import gcd
    g = gcd(e, f)
    e2, f2 = e // g, f // g
    n = 1
    while (n + 1) ** e2 < b ** f2:
        n += 1
    return n


def check(e=150, f=325, b=3):
    n = 1
    while (n + 1) ** e < b ** f:
        n += 1
    return n
