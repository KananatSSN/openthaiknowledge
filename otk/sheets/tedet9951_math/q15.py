"""ข้อ 15 — 76 · 76 = 5,776.

``check`` uses the last digits; d and f are the last digit of the second line and the first digit of the result."""
PARAMS = {'d': 2, 'f': 5}
ANSWER = 76
VARIANTS = [{'d': 4, 'f': 4}]


def solve(d=2, f=5):
    good = []
    for n in range(10, 100):
        a, b = divmod(n, 10)
        x, y = n * b, n * a
        if 99 < x < 1000 and 99 < y < 1000 and x % 10 == 6 and y % 10 == d and n * n // 1000 == f:
            good.append(n)
    assert len(good) == 1
    return good[0]


def check(d=2, f=5):
    found = set()
    for b in (4, 6):
        for a in range(1, 10):
            lines = str((10 * a + b) * b), str((10 * a + b) * a)
            if [len(t) for t in lines] == [3, 3] and lines[1][-1] == str(d) and str(int(lines[0]) + int(lines[1] + '0')).zfill(5)[1] == str(f):
                found.add(10 * a + b)
    return found.pop() if len(found) == 1 else None

