"""ข้อ 21 — The population is all Thais, not those who answered; ข (parameter) and ค (statistic) are right.

``said`` gives, for ก, ข and ค, the term and the group it is taken from. The answer lists the correct ones.
``check`` strikes out the wrong ones."""

PARAMS = {'said': (('ประชากร', 'ตัวอย่าง'), ('พารามิเตอร์', 'ทั้งหมด'), ('ค่าสถิติ', 'ตัวอย่าง'))}
ANSWER = 'ข, ค'
VARIANTS = [{'said': (('ประชากร', 'ทั้งหมด'), ('พารามิเตอร์', 'ตัวอย่าง'), ('ค่าสถิติ', 'ตัวอย่าง'))},
            {'said': (('ประชากร', 'ทั้งหมด'), ('พารามิเตอร์', 'ทั้งหมด'), ('ค่าสถิติ', 'ทั้งหมด'))}]


def solve(said=PARAMS['said']):
    group = {'ประชากร': 'ทั้งหมด', 'พารามิเตอร์': 'ทั้งหมด', 'ค่าสถิติ': 'ตัวอย่าง'}
    return ', '.join(k for k, (term, taken) in zip('กขค', said) if group[term] == taken)


def check(said=PARAMS['said']):
    wrong = {('ประชากร', 'ตัวอย่าง'), ('พารามิเตอร์', 'ตัวอย่าง'), ('ค่าสถิติ', 'ทั้งหมด')}
    return ', '.join(k for k, pair in zip('กขค', said) if pair not in wrong)
