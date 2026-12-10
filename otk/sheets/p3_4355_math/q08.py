"""ข้อ 8 — 70,342 = 70,000 + 300 + 40 + 2 (option 3).

The answer is the tuple of nonzero place values, largest first. ``check`` peels powers of ten off arithmetically."""

PARAMS = {'n': 70342}
ANSWER = (70000, 300, 40, 2)
VARIANTS = [{'n': 77342}, {'n': 70312}, {'n': 40506}]


def solve(n=70342):
    s = str(n)
    return tuple(int(c) * 10 ** (len(s) - 1 - i) for i, c in enumerate(s) if c != '0')


def check(n=70342):
    out, p = [], 10 ** 12
    while p:
        d = n // p % 10
        if d:
            out.append(d * p)
        p //= 10
    return tuple(out)
