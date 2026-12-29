"""ข้อ 15 — r₁ is the triangle on 7.5 and 3.75, inside the triangle on 12 and 4.

``check`` compares the two regions on a fine grid."""
PARAMS = {'c': 15}
ANSWER = '1'
VARIANTS = [{'c': 24}, {'c': 18}]


def solve(c=15):
    corners = (c / 2, c / 4)
    if corners[0] <= 12 and corners[1] <= 4:
        return '1'
    return '2' if corners[0] >= 12 and corners[1] >= 4 else 'ไม่มี'


def check(c=15):
    grid = [(i / 8, j / 8) for i in range(0, 120) for j in range(0, 60)]
    r1 = {(x, y) for x, y in grid if 2 * x + 4 * y <= c}
    r2 = {(x, y) for x, y in grid if x + 3 * y <= 12}
    truth = (r1 <= r2 and r1 != r2, r2 <= r1 and r1 != r2, r1 == r2, not r1 & r2)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
