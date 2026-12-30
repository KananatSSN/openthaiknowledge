"""ข้อ 16 — 3 + 2 + 2.

``check`` tests sides and diagonals from the corners; s lists the figures."""
PARAMS = {'s': ('square', 'right trapezoid', 'rhombus', 'rectangle')}
ANSWER = 7
VARIANTS = [{'s': ('square', 'square', 'rhombus', 'rectangle')}]


def solve(s=('square', 'right trapezoid', 'rhombus', 'rectangle')):
    score = {'square': 3, 'right trapezoid': 0, 'rhombus': 2, 'rectangle': 2}
    return sum(score[x] for x in s)


def check(s=('square', 'right trapezoid', 'rhombus', 'rectangle')):
    corners = {'square': (0, 2, 2 + 2j, 2j), 'right trapezoid': (0, 3, 3 + 3j, 2 + 3j), 'rhombus': (-3, -2j, 3, 2j), 'rectangle': (0, 3, 3 + 2j, 2j)}
    dot = lambda u, v: (complex(u).conjugate() * v).real
    total = 0
    for x in s:
        a, b, c, d = corners[x]
        total += b - a == c - d
        total += dot(c - a, d - b) == 0
        total += dot(b - a, c - b) == dot(c - b, d - c) == dot(d - c, a - d) == 0
    return total

