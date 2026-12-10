"""ข้อ 19 — the line graph reads 38 °C on Wednesday (option 3).

The answer is the value plotted for the given day. ``check`` walks the days in order."""

PARAMS = {'days': ['จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์', 'เสาร์', 'อาทิตย์'], 'temps': [39, 38, 38, 37, 37, 36, 37], 'day': 'พุธ'}
ANSWER = 38
VARIANTS = [{'day': 'เสาร์'}, {'day': 'จันทร์'}, {'temps': [38, 39, 37, 37, 36, 36, 37], 'day': 'อังคาร'}]


def solve(days=['จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์', 'เสาร์', 'อาทิตย์'], temps=[39, 38, 38, 37, 37, 36, 37], day='พุธ'):
    return dict(zip(days, temps))[day]


def check(days=['จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์', 'เสาร์', 'อาทิตย์'], temps=[39, 38, 38, 37, 37, 36, 37], day='พุธ'):
    for d, t in zip(days, temps):
        if d == day:
            return t
    return None
