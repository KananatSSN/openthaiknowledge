"""ข้อ 18 — vw = xy and v² + w² = x² give (v + w)² = (x + y)² − y², so y² = 37² − 35² = 144 and y = 12.

``check`` searches right triangles with whole sides; s is the 35 and t the 37."""
PARAMS = {'s': 35, 't': 37}
ANSWER = 12
VARIANTS = [{'s': 70, 't': 74}]


def solve(s=35, t=37):
    return round((t * t - s * s) ** 0.5)


def check(s=35, t=37):
    found = {t - x for v in range(1, s) for x in range(1, t) if v * v + (s - v) ** 2 == x * x and v * (s - v) == x * (t - x)}
    assert len(found) == 1
    return found.pop()
