"""ข้อ 17 — Data are secondary when the user did not collect them: only the Revenue Department uses a bank's data.

``uses`` gives (user, collector) for options 1–5, read from their wording; the answer is the option number.
``check`` strikes out the options with primary data."""

PARAMS = {'uses': (('ร้านค้าออนไลน์', 'ร้านค้าออนไลน์'), ('บริษัท', 'บริษัท'), ('กรมสรรพากร', 'ธนาคาร'),
                   ('ห้องสมุด', 'ห้องสมุด'), ('การรถไฟ', 'การรถไฟ'))}
ANSWER = 3
VARIANTS = [{'uses': (('โรงเรียน', 'โรงเรียน'), ('นักวิจัย', 'กรมอุตุนิยมวิทยา'), ('ร้านค้า', 'ร้านค้า'))},
            {'uses': (('บริษัท', 'หนังสือพิมพ์'), ('ห้องสมุด', 'ห้องสมุด'))},
            {'uses': (('ก', 'ก'), ('ข', 'ข'), ('ค', 'ค'), ('ง', 'จ'))}]


def solve(uses=PARAMS['uses']):
    option, = [i for i, (user, collector) in enumerate(uses, 1) if user != collector]
    return option


def check(uses=PARAMS['uses']):
    left = set(range(1, len(uses) + 1))
    for i, pair in enumerate(uses, 1):
        if len(set(pair)) == 1:                  # collected by the user: primary
            left.discard(i)
    assert len(left) == 1
    return left.pop()
