"""ข้อ 10 — The side is the shortest edge, 12 cm.

``check`` tries the side; w is the 12 cm."""
PARAMS = {'w': 12}
ANSWER = 864
VARIANTS = [{'w': 10}]


def solve(w=12):
    return 6 * min(20, w, 14) ** 2


def check(w=12):
    a = 0
    while all(a + 1 <= edge for edge in (20, w, 14)):
        a += 1
    return sum(a * a for _ in range(6))

