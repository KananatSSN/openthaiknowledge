"""ข้อ 12 — 7 mm is 0.007 m. The answer is the option number.

``check`` works in tenths of a millimetre; o lists the statements."""
PARAMS = {'o': ['sum', 'worker', 'soldier', 'two', 'least']}
ANSWER = 2
VARIANTS = [{'o': ['worker', 'soldier', 'two', 'least', 'sum']}]


def solve(o=['sum', 'worker', 'soldier', 'two', 'least']):
    w, s, m, r = 7, 13, 11, 20
    true = {'sum': w + r == 27, 'worker': w == 70, 'soldier': s - m == 2, 'two': 2 * w < r, 'least': w == min(w, s, m, r)}
    return next(k for k, x in enumerate(o, 1) if not true[x])


def check(o=['sum', 'worker', 'soldier', 'two', 'least']):
    size = {'worker': 70, 'soldier': 130, 'male': 110, 'queen': 200}
    wrong = []
    if size['worker'] + size['queen'] != 270:
        wrong.append('sum')
    if 7 * 10000 // 100 != size['worker']:
        wrong.append('worker')
    if size['soldier'] != size['male'] + 20:
        wrong.append('soldier')
    if 2 * size['worker'] >= size['queen']:
        wrong.append('two')
    if min(size, key=size.get) != 'worker':
        wrong.append('least')
    assert len(wrong) == 1
    return o.index(wrong[0]) + 1

