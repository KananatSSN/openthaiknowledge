"""ข้อ 15 — −3 ≤ x ≤ 3 and −8 ≤ y ≤ 4: x + y is in [−11, 7], x − y in [−7, 11] and y² in [0, 64]: statements 1 and 2.

``check`` finds the values on a net of quarters; c is the 10."""
PARAMS = {'c': 10}
ANSWER = '1, 2'
VARIANTS = [{'c': 13}]


def solve(c=10):
    top, low = (c + 2) / 3, 2 - c
    return '1, 2' if (low, top) == (-8, 4) else 'ไม่มี' if top > 4 else '1, 2'


def check(c=10):
    xs = [k / 4 for k in range(-80, 81) if 36 + 5 * (k / 4) ** 2 - (k / 4) ** 4 >= 0]
    ys = [k / 4 for k in range(-200, 201) if 2 * abs(k / 4 - 1) <= c - k / 4]
    good = (all(-11 <= x + y <= 7 for x in xs for y in ys), all(-7 <= x - y <= 11 for x in xs for y in ys),
            all(16 <= y * y <= 64 for y in ys))
    return ', '.join(k for k, ok in zip('123', good) if ok) or 'ไม่มี'
