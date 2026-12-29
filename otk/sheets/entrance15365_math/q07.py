"""ข้อ 7 — the child is 120 − 1.8 · 8 = 105.6 cm tall; put that in the equation.

``check`` moves from the point of the two means along the line."""
PARAMS = {'z': -1.8, 'mean': 120, 's': 8}
ANSWER = 149.84
VARIANTS = [{'z': 1.5}, {'s': 5}]


def solve(z=-1.8, mean=120, s=8):
    return round(0.9 * (mean + z * s) + 54.8, 6)


def check(z=-1.8, mean=120, s=8):
    father_mean = 0.9 * mean + 54.8
    return round(father_mean + z * (0.9 * s), 6)
