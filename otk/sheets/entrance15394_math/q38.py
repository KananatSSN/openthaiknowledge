"""ข้อ 38 — Off the true 10 g by 1, 0, 1, 1, 0, 3 (6 in all) against 0, 1, 1, 2, 3, 1 (8 in all).

``check`` compares the squares of the errors."""
PARAMS = {'swap': False}                        # the two columns exchanged
ANSWER = '1'
VARIANTS = [{'swap': True}]
_A, _B = (9, 10, 9, 9, 10, 7), (10, 9, 9, 8, 7, 9)


def _pick(a, b, swap):
    a, b = (b, a) if swap else (a, b)
    return '1' if a < b else '2' if a > b else '3'


def solve(swap=False):
    return _pick(sum(abs(x - 10) for x in _A), sum(abs(x - 10) for x in _B), swap)


def check(swap=False):
    return _pick(sum((x - 10) ** 2 for x in _A), sum((x - 10) ** 2 for x in _B), swap)
