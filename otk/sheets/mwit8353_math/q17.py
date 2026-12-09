"""ข้อ 17 — the largest four-digit multiple of 8 and 12 (of 24) is 9984; its last two digits are 84.

The answer is the last two digits. ``check`` counts down from 9999.
"""

from math import lcm

PARAMS = {"a": 8, "b": 12}
ANSWER = 84
VARIANTS = [{"a": 7, "b": 11}, {"a": 9, "b": 15}, {"a": 16, "b": 25}]


def solve(a=8, b=12):
    m = lcm(a, b)
    return (9999 // m * m) % 100


def check(a=8, b=12):
    n = 9999
    while n % a or n % b:
        n -= 1
    return n % 100
