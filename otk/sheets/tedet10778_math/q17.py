"""ข้อ 17 — 25 − 9.

``check`` tries all rectangles; w is the 20 cm."""
PARAMS = {'w': 20}
ANSWER = 16
VARIANTS = [{'w': 26}]


def solve(w=20):
    h = w // 2
    return (h // 2) * (h - h // 2) - (h - 1)


def check(w=20):
    areas = [a * b for a in range(1, w) for b in range(1, w) if 2 * a + 2 * b == w]
    return max(areas) - min(areas)

