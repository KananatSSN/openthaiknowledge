"""ข้อ 29 — 3 · 3 · 3 · 3 · 3 · 3.

``check`` divides the triangles again and again; n is the 6 times."""
PARAMS = {'n': 6}
ANSWER = 729
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 3 ** n


def check(n=6):
    # small triangles of the last size, in rows of the shape: the white ones have no common binary digit
    return sum(r & c == 0 for r in range(2 ** n) for c in range(2 ** n) if r + c < 2 ** n)

