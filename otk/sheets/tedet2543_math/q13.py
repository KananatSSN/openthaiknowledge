"""ข้อ 13 — The area is 16 + 12(n − 1) = 12n + 4.

``check`` covers small squares for one and more sheets; s is the side 4."""
PARAMS = {'s': 4}
ANSWER = 16
VARIANTS = [{'s': 6}]


def solve(s=4):
    new = s * s - (s // 2) ** 2
    return new + (s * s - new)


def check(s=4):
    def seen(n):
        cells = set()
        for k in range(n):                       # each sheet is moved by half a side both ways
            cells |= {(x + k * s // 2, y + k * s // 2) for x in range(s) for y in range(s)}
        return len(cells)
    a = seen(6) - seen(5)
    assert a == seen(5) - seen(4)
    b = seen(6) - 6 * a
    return a + b

