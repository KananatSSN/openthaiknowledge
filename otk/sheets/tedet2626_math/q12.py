"""ข้อ 12 — 10A + 12B = 100C, so A = 4, B = 5 and C = 1.

``check`` tries the three-digit sums; m is the digit repeated at the end, 'A'."""
PARAMS = {'m': 'A'}
ANSWER = 2
VARIANTS = [{'m': 'B'}]


def solve(m='A'):
    found = [(a, b, c) for a in range(1, 10) for b in range(1, 10) for c in range(1, 10) if len({a, b, c}) == 3 and 21 * a + 12 * b == 100 * c + 11 * (a if m == 'A' else b)]
    return found[0][1] - found[0][0] + found[0][2] if len(found) == 1 else None


def check(m='A'):
    for total in range(100, 300):
        c, x, y = total // 100, total // 10 % 10, total % 10
        if x != y or x in (0, c):
            continue
        for other in range(1, 10):
            a, b = (x, other) if m == 'A' else (other, x)
            if other not in (x, c) and (10 * a + b) * 2 + 10 * b + a == total:
                return b - a + c
    return None

