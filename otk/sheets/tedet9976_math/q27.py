"""ข้อ 27 — 12 and 4.

``check`` tries the number of 5s; p is the number of points."""
PARAMS = {'p': 68}
ANSWER = 16
VARIANTS = [{'p': 31}]


def solve(p=68):
    found = [a + b for a in range(1, p) for b in range(1, a) if 4 * a + 5 * b == p]
    assert len(found) == 1
    return found[0]


def check(p=68):
    fits = []
    for b in range(1, p // 5 + 1):
        a, rest = divmod(p - 5 * b, 4)
        if rest == 0 and a > b:
            fits.append(a + b)
    return fits[0] if len(fits) == 1 else None

