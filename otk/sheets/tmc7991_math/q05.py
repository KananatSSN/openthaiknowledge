"""ข้อ 5 — With C = 1 the system gives M = 2, T = 1, I = −1: −1 + 1/2 + 2 − 1 = 1/2.

``check`` searches whole numbers that satisfy the system; s is the sign of the last fraction."""
PARAMS = {'s': 1}
ANSWER = 1 / 2
VARIANTS = [{'s': -1}]


def solve(s=1):
    return -1 + 1 / 2 + 2 - s


def check(s=1):
    values, r = set(), [k for k in range(-8, 9) if k]
    for i in r:
        for t in r:
            for m in r:
                for c in r:
                    if i == t - m and t == m - c and m == c - i:
                        values.add(i / t + t / m + m / c + s * c / i)
    assert len(values) == 1
    return values.pop()
