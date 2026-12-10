"""ข้อ 7 — 82,916 = 80,000 + 2,000 + 900 + 10 + 6 (option 1); options 2 and 4 add to the same number but merge places, which is not the expanded form.

The answer is the tuple of nonzero place values, largest first. ``check`` peels powers of ten off arithmetically."""

PARAMS = {'n': 82916}
ANSWER = (80000, 2000, 900, 10, 6)
VARIANTS = [{'n': 82096}, {'n': 28619}, {'n': 50017}]


def solve(n=82916):
    s = str(n)
    return tuple(int(c) * 10 ** (len(s) - 1 - i) for i, c in enumerate(s) if c != '0')


def check(n=82916):
    out, p = [], 10 ** 12
    while p:
        d = n // p % 10
        if d:
            out.append(d * p)
        p //= 10
    return tuple(out)
