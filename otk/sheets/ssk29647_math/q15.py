"""ข้อ 1.15 — compare logarithms: 30 log 2 ≈ 9.03, 20 log 3 ≈ 9.54, 10 log 6 ≈ 7.78, 15 log 5 ≈ 10.48: d = 5¹⁵ is largest.

The answer is the option. ``check`` compares the integers."""

PARAMS = {'nums': ((2, 30), (3, 20), (6, 10), (5, 15))}
ANSWER = 4
VARIANTS = [{'nums': ((2, 30), (3, 20), (6, 10))}, {'nums': ((2, 50), (5, 15))}, {'nums': ((7, 9), (3, 20))}]


def solve(nums=((2, 30), (3, 20), (6, 10), (5, 15))):
    import math
    logs = [e * math.log(b) for b, e in nums]
    return logs.index(max(logs)) + 1


def check(nums=((2, 30), (3, 20), (6, 10), (5, 15))):
    vals = [b ** e for b, e in nums]
    return vals.index(max(vals)) + 1
