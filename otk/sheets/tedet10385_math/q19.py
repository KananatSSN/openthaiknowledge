"""ข้อ 19 — a − 1 is a multiple of 2 and 3, and so is b.

``check`` tests the roots themselves; m is the lower bound 1."""
PARAMS = {'m': 1}
ANSWER = 13
VARIANTS = [{'m': 6}]


def solve(m=1):
    a = next(a for a in range(m + 1, 99) if (a - 1) % 6 == 0)
    b = next(b for b in range(m + 1, 99) if b % 6 == 0)
    return a + b


def check(m=1):
    def root(v, p):
        k = round(v ** (1 / p))
        return k if k ** p == v else None
    out = [a + b for a in range(m + 1, 16) for b in range(m + 1, 14) if 2 ** (a + 1) * 5 ** b % 4 == 0 and root(2 ** (a + 1) * 5 ** b // 4, 2) and root(5 ** b, 3) and root(2 ** (a - 1), 3)]
    return min(out)

