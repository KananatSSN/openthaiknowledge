"""ข้อ 18 — He collected the data himself, at one time, and noted variety (qualitative) and weight (quantitative).

The parameters describe the survey. The answer is the option number. ``check`` strikes out options."""

PARAMS = {'own': True, 'one_time': True, 'recorded': ('สายพันธุ์', 'น้ำหนัก')}
ANSWER = 4
VARIANTS = [{'own': False}, {'recorded': ('น้ำหนัก',)}, {'one_time': False, 'recorded': ('น้ำหนัก',)}]
OPTIONS = ((True, False, {'ปริมาณ'}), (False, False, {'ปริมาณ'}), (True, True, {'ปริมาณ'}),
           (True, True, {'คุณภาพ', 'ปริมาณ'}), (False, True, {'คุณภาพ', 'ปริมาณ'}))
KIND = {'สายพันธุ์': 'คุณภาพ', 'น้ำหนัก': 'ปริมาณ'}


def solve(own=True, one_time=True, recorded=('สายพันธุ์', 'น้ำหนัก')):
    # (primary, cross-sectional, kinds of data) of options 1–5
    return OPTIONS.index((own, one_time, {KIND[r] for r in recorded})) + 1


def check(own=True, one_time=True, recorded=('สายพันธุ์', 'น้ำหนัก')):
    left = {1, 2, 3, 4, 5}
    left -= {2, 5} if own else {1, 3, 4}
    left -= {1, 2} if one_time else {3, 4, 5}
    left -= {1, 2, 3} if 'สายพันธุ์' in recorded else {4, 5}
    option, = left
    return option
