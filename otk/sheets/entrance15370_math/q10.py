"""ข้อ 10 — −1 ≤ x ≤ ½ and −1 ≤ x ≤ 5: only −1 and 0 are whole.

``check`` searches each universe."""
PARAMS = {'r': 3}
ANSWER = '4'
VARIANTS = [{'r': 2}]


def solve(r=3):
    # |x − 2| ≤ r and −1 ≤ x ≤ ½
    return '4' if 2 - r <= -1 else 'ไม่มี'


def check(r=3):
    U = (range(2, 100, 2), range(1, 100, 2), range(-2, -100, -2), range(-1, -100, -2))
    return ', '.join(str(i) for i, u in enumerate(U, 1)
                     if any(2 * x * x + x - 1 <= 0 and (x * x - 4 * x + 4) ** 0.5 <= r for x in u)) or 'ไม่มี'
