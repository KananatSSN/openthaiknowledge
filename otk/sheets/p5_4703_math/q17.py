"""ข้อ 17 — width 15 cm and length 3 × 15 = 45 cm give 2 × (15 + 45) = 120 cm of lace (option 2).

The answer is the perimeter for width w and length k·w. ``check`` walks the four sides."""

PARAMS = {'w': 15, 'k': 3}
ANSWER = 120
VARIANTS = [{'w': 20}, {'k': 4}, {'w': 12, 'k': 2}]


def solve(w=15, k=3):
    return 2 * (w + k * w)


def check(w=15, k=3):
    return sum((w, k * w, w, k * w))
