"""ข้อ 13 — 0.6 is a third of 1.8. The answer is the option number.

``check`` works in centimetres; o lists the statements."""
PARAMS = {'o': ['double', 'second', 'longer', 'sum', 'half']}
ANSWER = 5
VARIANTS = [{'o': ['second', 'longer', 'sum', 'half', 'double']}]


def solve(o=['double', 'second', 'longer', 'sum', 'half']):
    white, canyon, ghost, fruit = 2, 1, 3, 9
    true = {'double': white == 2 * canyon, 'second': sorted((white, canyon, ghost, fruit))[-2] == ghost, 'longer': 20 * (fruit - canyon) == 160, 'sum': white + canyon + ghost < fruit, 'half': 2 * ghost == fruit}
    return next(k for k, x in enumerate(o, 1) if not true[x])


def check(o=['double', 'second', 'longer', 'sum', 'half']):
    cm = {'white': 40, 'canyon': 20, 'ghost': 60, 'fruit': 180}
    wrong = []
    if cm['white'] / cm['canyon'] != 2:
        wrong.append('double')
    if sum(x > cm['ghost'] for x in cm.values()) != 1:
        wrong.append('second')
    if cm['fruit'] != cm['canyon'] + 160:
        wrong.append('longer')
    if sum(cm.values()) >= 2 * cm['fruit']:
        wrong.append('sum')
    if cm['fruit'] / cm['ghost'] != 2:
        wrong.append('half')
    assert len(wrong) == 1
    return o.index(wrong[0]) + 1

