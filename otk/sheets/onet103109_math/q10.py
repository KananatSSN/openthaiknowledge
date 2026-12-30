"""ข้อ 10 — Half of the curved surface: 22/7 · 7 · 20 = 440 (the ends stay open).

``check`` adds the strips of the half circle; w is the 20."""
PARAMS = {'w': 20}
ANSWER = 440
TOL = 1e-06
VARIANTS = [{'w': 30}]


def solve(w=20):
    return 22 * w


def check(w=20):
    # half of the circumference 2 · 22/7 · 7
    return sum(2 * 22 / 7 * 7 / 2 / 1000 * w for _ in range(1000))

