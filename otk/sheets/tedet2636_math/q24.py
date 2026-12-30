"""ข้อ 24 — Triangles with the centre inside.

``check`` looks at the arcs between the corners; n is the 5 dots."""
PARAMS = {'n': 5}
ANSWER = 5
VARIANTS = [{'n': 7}]


def solve(n=5):
    k = (n - 1) // 2
    return n * (n - 1) * (n - 2) // 6 - n * k * (k - 1) // 2


def check(n=5):
    return sum(max(b - a, c - b, n - c + a) * 2 < n for a in range(n) for b in range(a + 1, n) for c in range(b + 1, n))

