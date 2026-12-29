"""ข้อ 35 — The slope is 2: 3x² − 1 = 2, x = ±1, and the lines through (1, 1) and (−1, 1) are 2x − y − 1 = 0 and 2x − y + 3 = 0.

``check`` tests the options for a double root with the curve."""
PARAMS = {'c': 1}                               # y = x³ − x + c
ANSWER = '4'
VARIANTS = [{'c': 0}]
_O = ((1, -3), (-0.5, 1.5), (-1, -3), (-1, 3))  # the two values of k in y = 2x + k


def solve(c=1):
    k = {c - 2, c + 2}                          # (±1, c) on y = 2x + k
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if set(o) == k) or 'ไม่มี'


def check(c=1):
    def touches(k):                             # x³ − 3x + (c − k) = 0
        return abs(-4 * (-3) ** 3 - 27 * (c - k) ** 2) < 1e-9
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(touches(k) for k in o)) or 'ไม่มี'
