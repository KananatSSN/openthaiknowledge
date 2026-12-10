"""ข้อ 18 — a 55 × 75 frame has area 4,125 cm² (option 4).

The answer is width × length. ``check`` counts unit squares."""

PARAMS = {'w': 55, 'ln': 75}
ANSWER = 4125
VARIANTS = [{'w': 60}, {'ln': 80}, {'w': 23, 'ln': 41}]


def solve(w=55, ln=75):
    return w * ln


def check(w=55, ln=75):
    return sum(1 for _ in range(w) for _ in range(ln))
