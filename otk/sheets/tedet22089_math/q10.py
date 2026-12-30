"""ข้อ 10 — 900 ÷ 8 = 112.5 and 3 · 18² ÷ 8 = 121.5. The answer is the option number.

``check`` works in halves; o lists the larger piece, the named piece and ten times its area."""
PARAMS = {'o': ('AA1215', 'AA1125', 'BB1125', 'BB1215', 'BA1215')}
ANSWER = 4
VARIANTS = [{'o': ('BB1215', 'AA1215', 'AA1125', 'BB1125', 'BA1215')}]


def solve(o=('AA1215', 'AA1125', 'BB1125', 'BB1215', 'BA1215')):
    area = {'A': 10 * 30 * 30 // 8, 'B': 10 * 3 * 18 * 18 // 8}
    large = max(area, key=area.get)
    return next(k for k, x in enumerate(o, 1) if x[0] == large and int(x[2:]) == area[x[1]])


def check(o=('AA1215', 'AA1125', 'BB1125', 'BB1215', 'BA1215')):
    square, circle = 30 * 30 / 2 / 4, 3 * 36 * 36 / 4 / 8
    fit = [k for k, x in enumerate(o, 1) if x[0] == 'AB'[circle > square] and int(x[2:]) / 10 == (square if x[1] == 'A' else circle)]
    return fit[0] if len(fit) == 1 else None

