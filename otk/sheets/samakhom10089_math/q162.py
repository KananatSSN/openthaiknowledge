"""ข้อ 162 — |b| ≤ 1 and the values at ±1, which add up to 4 + 2b ≤ 2, force b = −1, and then a = 0.

``check`` tests pairs (a, b) on a grid; k is the end of the interval, with the bound k² on the right."""
PARAMS = {'k': 1}
ANSWER = (0, -1)
VARIANTS = [{'k': 2}]


def solve(k=1):
    return 0, -k * k


def check(k=1):
    found = []
    xs = [i / 8 for i in range(-8 * k - 40, 8 * k + 41)]
    for i in range(-40, 41):
        for j in range(-40, 41):
            a, b = i / 8, j / 8
            if all((abs(2 * x * x + a * x + b) <= k * k) == (abs(x) <= k) for x in xs):
                found.append((a, b))
    assert len(found) == 1
    return found[0]
