"""ข้อ 3 — 8,550,072 = 8,000,000 + 500,000 + 50,000 + 70 + 2 (option 4).

The answer is the tuple of nonzero place values, largest first. ``solve`` reads the digit string; ``check`` peels powers of ten off arithmetically."""

PARAMS = {'n': 8550072}
ANSWER = (8000000, 500000, 50000, 70, 2)
VARIANTS = [{'n': 8505072}, {'n': 8050702}, {'n': 3400190}]


def solve(n=8550072):
    s = str(n)
    return tuple(int(d) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s) if d != '0')


def check(n=8550072):
    out, p = [], 10 ** 12
    while p:
        d = n // p % 10
        if d:
            out.append(d * p)
        p //= 10
    return tuple(out)
