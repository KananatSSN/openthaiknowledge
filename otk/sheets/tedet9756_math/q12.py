"""ข้อ 12 — The height is 8 cm; 4 · 5 · 2 inner boxes with 64 cm² each against 2,176 cm².

``check`` looks at every small box; v is the volume 5,376."""
PARAMS = {'v': 5376}
ANSWER = 384
VARIANTS = [{'v': 6720}]


def solve(v=5376):
    h = v // (24 * 28)
    return abs(4 * 5 * (h // 2 - 2) * 64 - 2 * (24 * 28 + 24 * h + 28 * h))


def check(v=5376):
    h = next(h for h in range(2, 100, 2) if 24 * 28 * h == v)
    size = (24 // 4, 28 // 4, h // 2)
    face = (4 * 2, 4 * 2, 4 * 4)
    blue = yellow = 0
    for x in range(size[0]):
        for y in range(size[1]):
            for z in range(size[2]):
                painted = [(p == 0) + (p == n - 1) for p, n in zip((x, y, z), size)]
                blue += sum(a * b for a, b in zip(painted, face))
                if not any(painted):
                    yellow += 2 * sum(face)
    return abs(yellow - blue)

