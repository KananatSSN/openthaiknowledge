"""ข้อ 26 — The diagonal 13 begins after 78 numbers.

``check`` fills the table; p is the place (10, 4)."""
PARAMS = {'p': (10, 4)}
ANSWER = 82
VARIANTS = [{'p': (9, 4)}]


def solve(p=(10, 4)):
    r, c = p
    d = r + c - 1
    return d * (d - 1) // 2 + c


def check(p=(10, 4)):
    n, r, c = 1, 1, 1
    while (r, c) != p:
        n += 1
        r, c = (r - 1, c + 1) if r > 1 else (c + 1, 1)
    return n

