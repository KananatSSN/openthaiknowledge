"""ข้อ 30 — Sₙ runs i, i − 1, −1, 0 with period 4, so Sₙ = −1 exactly when n ≡ 3 (mod 4): 11, 15, …, 99 — 23 values.

``target`` = (real, imaginary) of the wanted sum. ``check`` adds the powers of i one by one as Gaussian integers."""

PARAMS = {'lo': 10, 'hi': 100, 'target': (-1, 0)}
ANSWER = 23
VARIANTS = [{'target': (0, 0)}, {'target': (0, 1)}, {'lo': 1, 'hi': 50}]


def solve(lo=10, hi=100, target=(-1, 0)):
    cycle = {1: (0, 1), 2: (-1, 1), 3: (-1, 0), 0: (0, 0)}
    rs = [k for k, v in cycle.items() if v == tuple(target)]
    return sum(1 for n in range(lo, hi + 1) if n % 4 in rs)


def check(lo=10, hi=100, target=(-1, 0)):
    s, p, count = (0, 0), (1, 0), 0
    for n in range(1, hi + 1):
        p = (-p[1], p[0])                      # multiply by i
        s = (s[0] + p[0], s[1] + p[1])
        if n >= lo and s == tuple(target):
            count += 1
    return count
