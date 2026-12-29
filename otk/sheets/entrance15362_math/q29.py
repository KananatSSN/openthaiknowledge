"""ข้อ 29 — x² − 1 is below the X axis on (−1, 1): the integral is −4/3 and the area 4/3.

``check`` adds thin strips, with and without the sign."""
PARAMS = {'integral': 4 / 3, 'area': 4 / 3}
ANSWER = 'ข'
VARIANTS = [{'integral': -4 / 3}, {'area': 2 / 3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(integral=4 / 3, area=4 / 3):
    value = 2 * (1 / 3 - 1)
    return _label(abs(integral - value) < 1e-9, abs(area - abs(value)) < 1e-9)


def check(integral=4 / 3, area=4 / 3):
    n = 20000
    ys = [(-1 + (i + 0.5) * 2 / n) ** 2 - 1 for i in range(n)]
    return _label(abs(sum(ys) * 2 / n - integral) < 1e-6, abs(sum(abs(y) for y in ys) * 2 / n - area) < 1e-6)
