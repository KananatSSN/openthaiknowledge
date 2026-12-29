"""ข้อ 16 — the condition is |x − 1| ≤ |y − 3|, and |y − 3| reaches 3 at y = 0, so x runs to 4; at x = 3 every y ≤ 1 fits as well as 5.

``check`` tests a grid of points."""
PARAMS = {'domain': (0, 3), 'only': 5}
ANSWER = 'ไม่มี'
VARIANTS = [{'domain': (0, 4)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(domain=(0, 3), only=5):
    return _label(domain == (0, 1 + 3), False)


def check(domain=(0, 3), only=5):
    pts = [(i / 4, j / 4) for i in range(0, 41) for j in range(0, 21)
           if (i * i - j * j) / 16 - i / 2 + 3 * j / 2 <= 8]
    xs = [x for x, _ in pts]
    return _label((min(xs), max(xs)) == domain, {y for x, y in pts if x == 3 and y > 0} == {only})
