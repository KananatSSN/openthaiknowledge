"""ข้อ 13 — x + y ≤ 0 and x − 3y + 4 ≥ 0 above the axis: a triangle on the base (−4, 0)–(0, 0) with height 1.

``check`` adds the widths of thin level strips."""
PARAMS = {'c': 5}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'c': 3}, {'c': 7}]


def solve(c=5):
    base = c - 1
    return base * (base / 4) / 2


def check(c=5):
    n, top = 20000, 10
    h = top / n
    # at height y: 3y − (c − 1) ≤ x ≤ −y
    return sum(max(0, -y - (3 * y - c + 1)) * h for y in ((i + 0.5) * h for i in range(n)))
