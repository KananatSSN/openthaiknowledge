"""ข้อ 19 — x² − y² = 55² with y < 55 has only y = 48, x = 73, so 1320 is the only area and four options are impossible as printed.

Without y < 55 the areas 3630, 8250 and 41580 occur as well and only 3025, the printed key, is left. ``check`` searches the
triangles; small = False drops the condition y < 55."""
PARAMS = {'small': True}
ANSWER = '3025, 3630, 8250, 41580'
VARIANTS = [{'small': False}]


def solve(small=True):
    areas = set()
    for u in (1, 5, 11, 25):                                # u · v = 3025 with u < v
        y = (3025 // u - u) // 2
        if y < 55 or not small:
            areas.add(55 * y // 2)
    return ', '.join(str(v) for v in (1320, 3025, 3630, 8250, 41580) if v not in areas)


def check(small=True):
    areas = set()
    for y in range(1, 55 if small else 3000):
        x = round((55 * 55 + y * y) ** 0.5)
        if x > 55 and x * x == 55 * 55 + y * y:
            areas.add(55 * y / 2)
    return ', '.join(str(v) for v in (1320, 3025, 3630, 8250, 41580) if v not in areas)
