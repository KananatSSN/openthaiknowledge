"""ข้อ 14 — x must stay in [−1, 3], and some y must lie beyond 2: only [−0.5, 2.5].

``check`` tests points of each interval."""
PARAMS = {'c': 4}
ANSWER = '4'
VARIANTS = [{'c': 1}]
_I = ((-3, 0), (-1.5, 1.5), (-1, 2), (-0.5, 2.5))


def solve(c=4):
    r = c ** 0.5
    return ', '.join(str(i) for i, (a, b) in enumerate(_I, 1) if a >= -1 and b <= 3 and (b > r or a < -r)) or 'ไม่มี'


def check(c=4):
    out = []
    for i, (a, b) in enumerate(_I, 1):
        U = [a + (b - a) * k / 200 for k in range(201)]
        if all(x * x <= 2 * x + 3 + 1e-9 for x in U) and any(y * y - c > 1e-9 for y in U):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
