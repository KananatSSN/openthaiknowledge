"""ข้อ 46 — Mean 4.17 < median 4.5 < mode 5: skewed to the left; the variance is 361/18 − (75/18)² = 2.694, 2.7 when rounded.

``check`` takes the third moment, and the variance from the differences of all pairs."""
PARAMS = {'flip': False}                        # every value x is replaced by 8 − x
ANSWER = '3'
VARIANTS = [{'flip': True}]
_X = (5, 2, 6, 5, 4, 5, 1, 7, 6, 5, 4, 2, 4, 5, 4, 1, 5, 4)
_O = {('right', 2.7): '1', ('right', 7.5): '2', ('left', 2.7): '3', ('left', 7.5): '4'}


def solve(flip=False):
    x = sorted(8 - v if flip else v for v in _X)
    mean, median, mode = sum(x) / 18, (x[8] + x[9]) / 2, max(x, key=x.count)
    side = 'left' if mean < median < mode else 'right' if mean > median > mode else None
    return _O.get((side, round(sum(v * v for v in x) / 18 - mean ** 2, 1)), '5')


def check(flip=False):
    x = [8 - v if flip else v for v in _X]
    m = sum(x) / 18
    side = 'left' if sum((v - m) ** 3 for v in x) < 0 else 'right'
    var = sum((a - b) ** 2 for a in x for b in x) / (2 * 18 ** 2)
    return _O.get((side, round(var, 1)), '5')
