"""ข้อ 13 — Records kept by the school are secondary data for the university; phone numbers are labels; car counts are numbers. Only ก holds.

``recorder`` collected the grades and ``user`` uses them; ``means_sum`` says whether adding the phone
numbers would mean anything. ``check`` classifies each item and compares it with the claim."""

PARAMS = {'recorder': 'โรงเรียน', 'user': 'มหาวิทยาลัย', 'means_sum': False}
ANSWER = 'ก'
VARIANTS = [{'user': 'โรงเรียน'}, {'means_sum': True}, {'recorder': 'มหาวิทยาลัย', 'means_sum': True}]


def solve(recorder='โรงเรียน', user='มหาวิทยาลัย', means_sum=False):
    truth = {'ก': recorder != user, 'ข': means_sum, 'ค': False}
    return ', '.join(k for k, t in truth.items() if t)


def check(recorder='โรงเรียน', user='มหาวิทยาลัย', means_sum=False):
    actual = {
        'ก': 'ปฐมภูมิ' if user == recorder else 'ทุติยภูมิ',
        'ข': {True: 'เชิงปริมาณ', False: 'เชิงคุณภาพ'}[means_sum],
        'ค': 'เชิงปริมาณ',                        # a count of cars sold
    }
    claimed = {'ก': 'ทุติยภูมิ', 'ข': 'เชิงปริมาณ', 'ค': 'เชิงคุณภาพ'}
    return ', '.join(k for k in actual if actual[k] == claimed[k])
