"""ข้อ 14 — as tenth powers 2⁵⁰ = 32¹⁰, 3³⁰ = 27¹⁰ and 5²⁰ = 25¹⁰, so c < b < a.

The answer is the order of a = 2^e1, b = 3^e2, c = 5^e3, smallest first. ``solve`` compares logarithms;
``check`` compares the exact integers."""

import math

PARAMS = {'e1': 50, 'e2': 30, 'e3': 20}
ANSWER = 'c < b < a'
VARIANTS = [{'e1': 40}, {'e2': 40}, {'e1': 60, 'e2': 36, 'e3': 28}]


def solve(e1=50, e2=30, e3=20):
    logs = {'a': e1 * math.log(2), 'b': e2 * math.log(3), 'c': e3 * math.log(5)}
    return ' < '.join(sorted(logs, key=logs.get))


def check(e1=50, e2=30, e3=20):
    vals = {'a': 2 ** e1, 'b': 3 ** e2, 'c': 5 ** e3}
    return ' < '.join(sorted(vals, key=vals.get))
