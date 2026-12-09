"""ข้อ 14 — read as two dice (one die cannot show different faces): p = 5/6 (different), q = 1/6 (same), p − q = 2/3 ≈ 0.67.

The answer is p − q. ``check`` lists all rolls."""

PARAMS = {'faces': 6}
ANSWER = 2 / 3
VARIANTS = [{'faces': 4}, {'faces': 8}, {'faces': 12}]
TOL = 1e-12
NOTE = 'The stem says one roll of one die; read as two dice, as the only reading in which faces can differ.'


def solve(faces=6):
    return (faces - 1) / faces - 1 / faces


def check(faces=6):
    rolls = [(a, b) for a in range(faces) for b in range(faces)]
    p = sum(a != b for a, b in rolls) / len(rolls)
    return p - (1 - p)
