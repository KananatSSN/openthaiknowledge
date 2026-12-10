"""ข้อ 21 — A once in 5 places, the other four characters from {2, 4} using both: 5·(2⁴ − 2) = 70 codes.

The answer is the count. ``length`` is the code length and ``digits`` the number of traced digits. ``check`` lists every code."""

PARAMS = {'length': 5, 'digits': 2}
ANSWER = 70
VARIANTS = [{'length': 4}, {'digits': 3}, {'length': 6, 'digits': 3}]


def solve(length=5, digits=2):
    from math import comb
    rest = length - 1
    onto = sum((-1) ** k * comb(digits, k) * (digits - k) ** rest for k in range(digits + 1))
    return length * onto


def check(length=5, digits=2):
    from itertools import product
    syms = ["A"] + [str(d) for d in range(digits)]
    return sum(1 for c in product(syms, repeat=length) if c.count("A") == 1 and all(s in c for s in syms))
