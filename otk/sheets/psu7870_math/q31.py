"""ข้อ 31 — a steps of +1, b of +2, c of −1 with a + b + c = 6 and a + 2b − c = 6 force b = 2c: (6, 0, 0), (3, 2, 1), (0, 4, 2), i.e.
1 + 60 + 15 = 76 of 729.

The answer is the probability. ``check`` lists every sequence."""

PARAMS = {'steps': (1, 2, -1), 'n': 6, 'target': 6}
ANSWER = 76 / 729
VARIANTS = [{'target': 3}, {'n': 5, 'target': 5}, {'steps': (1, 2, -2)}]
TOL = 1e-12


def solve(steps=(1, 2, -1), n=6, target=6):
    from math import factorial
    k = len(steps)
    ways = 0

    def go(i, left, pos, denom):
        nonlocal ways
        if i == k - 1:
            if pos + left * steps[i] == target:
                ways += factorial(n) // (denom * factorial(left))
            return
        for c in range(left + 1):
            go(i + 1, left - c, pos + c * steps[i], denom * factorial(c))

    go(0, n, 0, 1)
    return ways / len(steps) ** n


def check(steps=(1, 2, -1), n=6, target=6):
    from itertools import product
    return sum(1 for s in product(steps, repeat=n) if sum(s) == target) / len(steps) ** n
