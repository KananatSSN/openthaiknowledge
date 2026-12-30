"""ข้อ 26 — 40 + 29 = 69.

``check`` tries the last digit; c is the number on the card."""
PARAMS = {'c': '122436481123354'}
ANSWER = 1
VARIANTS = [{'c': '122436481123344'}]


def solve(c='122436481123354'):
    d = [int(x) for x in c]
    return -(2 * sum(d[::2]) + sum(d[1::2])) % 10


def check(c='122436481123354'):
    total = 0
    for k, x in enumerate(c, 1):
        total += int(x) * (2 if k % 2 else 1)
    return next(x for x in range(10) if (total + x) % 10 == 0)

