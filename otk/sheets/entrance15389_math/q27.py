"""ข้อ 27 — y = 2x − x² + c; c = 3 gives the area 9 above the axis and c = −3 gives 9 below it.

The printed key has only the point (3, 0). ``check`` adds strips of |y| for the curve through each point."""
PARAMS = {'area': 9}
ANSWER = '1, 3'
VARIANTS = [{'area': 3}]
_O = ((3, 0), (1, 0), (0, -3), (0, -1))


def solve(area=9):
    out = []
    for i, (x, y) in enumerate(_O, 1):
        c = y - 2 * x + x * x
        ends = [0.0] + sorted(r for r in (1 - (1 + c) ** 0.5, 1 + (1 + c) ** 0.5) if 0 < r < 3) + [3.0] if c > -1 else [0.0, 3.0]
        F = [t * t - t ** 3 / 3 + c * t for t in ends]
        if abs(sum(abs(b - a) for a, b in zip(F, F[1:])) - area) < 1e-9:
            out.append(str(i))
    return ', '.join(out)


def check(area=9):
    n, out = 3000, []
    for i, (x, y) in enumerate(_O, 1):
        c = y - 2 * x + x * x
        s = sum(abs(2 * t - t * t + c) for t in (3 * (k + 0.5) / n for k in range(n))) * 3 / n
        if abs(s - area) < 1e-4:
            out.append(str(i))
    return ', '.join(out)
