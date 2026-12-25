"""ข้อ 46 — a + b = 26, and the two middle numbers add to 14: 6 and 8. So the numbers are 8 and 18: 10.

``mean`` and ``median`` are the 8 and 7. ``check`` tries whole numbers."""
PARAMS = {'mean': 8, 'median': 7}
ANSWER = 10
VARIANTS = [{'mean': 9}, {'median': 8}, {'mean': 10}]


def solve(mean, median):
    a = 2 * median - 6
    return abs(6 * mean - 22 - 2 * a)


def check(mean, median):
    out = set()
    for a in range(-60, 61):
        b = 6 * mean - 22 - a
        v = sorted((2, 3, 6, 11, a, b))
        if v[2] + v[3] == 2 * median:
            out.add(abs(a - b))
    return out.pop() if len(out) == 1 else None
