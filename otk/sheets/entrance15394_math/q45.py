"""ข้อ 45 — (x − 1) + 2(2x − 7) = 0 gives (3, 2): 2·5.

``check`` searches along the line."""
PARAMS = {'px': 1, 'py': 3}
ANSWER = 10
VARIANTS = [{'px': 6, 'py': 3}]


def solve(px=1, py=3):
    a = (px + 2 * (py + 4)) / 5
    b = 2 * a - 4
    return b * (a + b)


def check(px=1, py=3):
    a = min((k / 100 for k in range(-2000, 2001)), key=lambda x: (x - px) ** 2 + (2 * x - 4 - py) ** 2)
    return (2 * a - 4) * (a + 2 * a - 4)
