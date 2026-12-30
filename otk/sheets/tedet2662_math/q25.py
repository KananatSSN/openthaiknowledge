"""ข้อ 25 — 483 and 730.

``check`` fills the whole table; f is the first number 5 of B's row."""
PARAMS = {'f': 5}
ANSWER = 247
VARIANTS = [{'f': 9}]


def solve(f=5):
    row = [15, 39, 76, 127, 193, 275]
    def under(first, above):
        out = [first]
        for v in above:
            out.append(out[-1] + v)
        return out[1:]
    b = under(f, row)
    return abs(under(7, b)[3] - b[5])


def check(f=5):
    t = {(0, c): 10 + c for c in range(1, 7)}
    for r, first in enumerate((1, 3, f, 7), 1):
        t[r, 0] = first
        for c in range(1, 7):
            t[r, c] = t[r - 1, c] + t[r, c - 1]
    assert [t[2, c] for c in range(1, 7)] == [15, 39, 76, 127, 193, 275]
    return abs(t[4, 4] - t[3, 6])

