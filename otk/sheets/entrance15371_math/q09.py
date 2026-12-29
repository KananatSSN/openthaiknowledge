"""ข้อ 9 — f⁻¹(x) = x² only for x ≥ 0, so A = {1}: 1 − 1 − 6 ≠ 0 but 1 + 2 − 3 = 0, (1) false and (2) true.

The printed key says both are false. ``check`` finds A among tenths, keeping to the domains of f and f⁻¹."""
PARAMS = {'s': 2}
ANSWER = '(2)'
VARIANTS = [{'s': 12}, {'s': 6}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(s=2):
    r = ((1 + 4 * s) ** 0.5 - 1) / 2            # x² + x = s with x ≥ 0
    return _label(r in (3, -2), r in (1, -3))


def check(s=2):
    A = []
    for k in range(-100, 101):
        # y = f⁻¹(x) means √y = x, so x ≥ 0; f(x) needs x ≥ 0 too
        if k >= 0 and k * k + 10 * k == 100 * s:
            A.append(k)
    return _label(any(k * k - 10 * k - 600 == 0 for k in A), all(k * k + 20 * k - 300 == 0 for k in A))
