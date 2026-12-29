"""ข้อ 30 — 138/116 is 1.19 but 138/107 is 1.29.

``check`` rounds the rises to whole per cents."""
PARAMS = {'i40': 138}
ANSWER = '(1)'
VARIANTS = [{'i40': 140}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(i40=138):
    return _label(abs(i40 / 116 - 1.19) < 0.005, abs(i40 / 107 - 1.31) < 0.005)


def check(i40=138):
    return _label(round(100 * (i40 - 116) / 116) == 19, round(100 * (i40 - 107) / 107) == 31)
