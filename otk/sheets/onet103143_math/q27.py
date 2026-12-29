"""ข้อ 27 — The teacher graded the reports in person, so the data are primary, and grades such as ดี are qualities: ข้อมูลปฐมภูมิ เชิงคุณภาพ.

``own`` says who collected the data and ``values`` what was recorded. ``check`` sees whether the values can be added up."""
GRADES = ('ดีเยี่ยม', 'ดี', 'พอใช้', 'ต้องแก้ไข')
PARAMS = {'own': True, 'values': GRADES}
ANSWER = 'ข้อมูลปฐมภูมิ เชิงคุณภาพ'
VARIANTS = [{'own': False}, {'values': (18, 15, 11, 7)}]


def solve(own=True, values=GRADES):
    source = 'ปฐมภูมิ' if own else 'ทุติยภูมิ'
    kind = 'คุณภาพ' if all(isinstance(v, str) for v in values) else 'ปริมาณ'
    return f'ข้อมูล{source} เชิง{kind}'


def check(own=True, values=GRADES):
    try:
        sum(values)
        kind = 'ปริมาณ'
    except TypeError:
        kind = 'คุณภาพ'
    return 'ข้อมูล' + {True: 'ปฐมภูมิ', False: 'ทุติยภูมิ'}[own] + ' เชิง' + kind
