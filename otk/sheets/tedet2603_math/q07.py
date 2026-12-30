"""ข้อ 7 — x² − 5² = 3² − 4², since both sides are the difference of the squared heights.

``check`` builds the rectangle with coordinates; c is the 5."""
PARAMS = {'c': 5}
ANSWER = 18
VARIANTS = [{'c': 6}]


def solve(c=5):
    return 9 - 16 + c * c


def check(c=5):
    out = set()
    for h in (5.0, 5.5, 6.0):               # the height AB of the rectangle
        y = (h * h + 9 - 16) / (2 * h)       # P and Q lie y below AD
        q2 = c * c - (h - y) ** 2
        out.add(round(q2 + y * y, 9))
    return out.pop() if len(out) == 1 else None

