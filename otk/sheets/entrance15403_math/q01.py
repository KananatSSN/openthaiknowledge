"""ข้อ 1 — Only Friday morning is free for all: ก. and ค. share Monday, Thursday and Friday mornings, ข. teaches on Thursday morning and ง. on Monday morning.

``check`` marks the teaching hours in a timetable."""
PARAMS = {'b': ('จ2', 'พฤ1')}                    # the hours when ข. teaches; 1 is the morning
ANSWER = '4'
VARIANTS = [{'b': ('จ2', 'ศ1')}]
_O = ('จ1', 'พ1', 'พฤ1', 'ศ1')


def solve(b=('จ2', 'พฤ1')):
    a = {'จ1', 'จ2', 'พ1', 'พฤ1', 'ศ1', 'ศ2'}
    c = {'จ1', 'อ1', 'พ2', 'พฤ1', 'ศ1'}
    d = {'จ2', 'อ2', 'พ1', 'พ2', 'พฤ1', 'ศ1', 'ศ2'}
    free = (a & c & d) - set(b)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o in free) or '5'


def check(b=('จ2', 'พฤ1')):
    all_ = [d + h for d in ('จ', 'อ', 'พ', 'พฤ', 'ศ') for h in '12']
    busy = {h: 0 for h in all_}
    for h in ('อ1', 'อ2', 'พ2', 'พฤ2') + tuple(b) + ('จ2', 'อ2', 'พ1', 'พฤ2', 'ศ2') + ('จ1', 'อ1', 'พฤ2'):
        busy[h] += 1
    free = [h for h in all_ if not busy[h]]
    return str(_O.index(free[0]) + 1) if len(free) == 1 else '5'
