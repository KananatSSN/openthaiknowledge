"""ข้อ 3 — 4,210,697 = 4,000,000 + 200,000 + 10,000 + 600 + 90 + 7 (option 2).

The answer is the tuple of nonzero place values, largest first. ``solve`` reads the digit string; ``check`` peels powers of ten off arithmetically."""

PARAMS = {'n': 4210697}
ANSWER = (4000000, 200000, 10000, 600, 90, 7)
VARIANTS = [{'n': 4021697}, {'n': 4216097}, {'n': 1000101}]


def solve(n=4210697):
    s = str(n)
    return tuple(int(d) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s) if d != '0')


def check(n=4210697):
    out, p = [], 10 ** 12
    while p:
        d = n // p % 10
        if d:
            out.append(d * p)
        p //= 10
    return tuple(out)
