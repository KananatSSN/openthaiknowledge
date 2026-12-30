"""ข้อ 1 — 2,800 ÷ 40 = 4,900 ÷ 70.

``check`` tries the number; p lists the pairs."""
PARAMS = {'p': ((40, 2800), (70, 4900))}
ANSWER = 70
VARIANTS = [{'p': ((40, 3200), (70, 5600))}]


def solve(p=((40, 2800), (70, 4900))):
    n = {b // a for a, b in p}
    assert len(n) == 1
    return n.pop()


def check(p=((40, 2800), (70, 4900))):
    return next(n for n in range(1, 999) if all(a * n == b for a, b in p))

