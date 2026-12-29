"""ข้อ 28 — 16,000 · 1.25 = 20,000, and 24,000/1.25 = 19,200.

``check`` compares cross products."""
PARAMS = {'index': 125, 'claim': 25000}
ANSWER = '(2)'
VARIANTS = [{'claim': 20000}, {'index': 120}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(index=125, claim=25000):
    return _label(16000 * index / 100 == claim, 24000 * 100 / index == 19200)


def check(index=125, claim=25000):
    return _label(claim * 100 == 16000 * index, 19200 * index == 24000 * 100)
