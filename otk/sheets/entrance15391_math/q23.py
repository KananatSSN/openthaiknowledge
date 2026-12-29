"""ข้อ 23 — 3(4²⁰ − 1)/(4 − 1) = 4²⁰ − 1, and 19·20·21/3 = 2660.

``check`` adds the terms."""
PARAMS = {'total': 2660}
ANSWER = '(1), (2)'
VARIANTS = [{'total': 2640}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(total=2660):
    return _label(True, 19 * 20 * 21 // 3 == total)


def check(total=2660):
    return _label(sum(3 * 4 ** k for k in range(20)) == 4 ** 20 - 1, sum(k * (k + 1) for k in range(1, 20)) == total)
