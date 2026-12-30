"""ข้อ 2 — From 5 to 6 the way goes to the north-east. The answer is the option number.

``check`` draws the way with coordinates; dx tells how point 6 lies from point 5."""
PARAMS = {'dx': 3}
ANSWER = 4
VARIANTS = [{'dx': -3}]


def solve(dx=3):
    return 4 if dx > 0 else None


def check(dx=3):
    p = [(0, 0), (1, 0), (1, -2), (0.1, -2.4), (1.9, -3.3), (1.9 + dx, -3.3 + 2.6)]
    cm = (1, 2, 1, 2, 4)

    def way(i):
        x, y = p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]
        return ('N' if y > 0 else 'S') + ('E' if x > 0 else 'W')
    ok = (3 * sum(cm) == 30, 3 * sum(cm[:2]) == 9, way(4) == 'SE' and 3 * cm[3] == 6, way(5) == 'NW' and 3 * cm[4] == 12)
    return next((k for k, w in enumerate(ok, 1) if not w), None)

