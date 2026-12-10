"""ข้อ 1.9 — cutting 5 cm squares from 120 × 180 cm leaves a 110 × 170 base and 5 cm sides: 93500 cm³.

The answer is the volume. ``check`` subtracts the folded walls."""

PARAMS = {'w': 120, 'ln': 180, 'c': 5}
ANSWER = 93500
VARIANTS = [{'c': 10}, {'w': 100}, {'w': 80, 'ln': 90, 'c': 15}]


def solve(w=120, ln=180, c=5):
    return (w - 2 * c) * (ln - 2 * c) * c


def check(w=120, ln=180, c=5):
    base = w * ln - 4 * c * c - 2 * c * (w - 2 * c) - 2 * c * (ln - 2 * c)
    return base * c
