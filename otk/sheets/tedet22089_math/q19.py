"""ข้อ 19 — 3 · (1 + 2 + 3 + 4 + 5).

``check`` lays the matches; n is the number of rows."""
PARAMS = {'n': 5}
ANSWER = 45
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 3 * n * (n + 1) // 2


def check(n=5):
    sides = set()
    for r in range(n):
        for c in range(r + 1):
            top, left, right = (r, c), (r + 1, c), (r + 1, c + 1)
            sides |= {(top, left), (top, right), (left, right)}
    return len(sides)

