"""ข้อ 25 — Data taken from reports of government offices were collected by others, so they are secondary data: option 4 is false.

``named`` gives what each statement claims, in option order. The answer lists the false statements by number.
``check`` decides each claim from two facts: who collected the data and whether arithmetic on it means something."""
FACTS = ('พรรณนา', 'คุณภาพ', 'ปฐมภูมิ', 'ทุติยภูมิ')
PARAMS = {'named': ('พรรณนา', 'คุณภาพ', 'ปฐมภูมิ', 'ปฐมภูมิ')}
ANSWER = '4'
VARIANTS = [{'named': FACTS}, {'named': ('อนุมาน', 'ปริมาณ', 'ปฐมภูมิ', 'ทุติยภูมิ')}]


def solve(named=('พรรณนา', 'คุณภาพ', 'ปฐมภูมิ', 'ปฐมภูมิ')):
    return ', '.join(str(i) for i, (a, b) in enumerate(zip(named, FACTS), 1) if a != b) or 'ไม่มี'


def check(named=('พรรณนา', 'คุณภาพ', 'ปฐมภูมิ', 'ปฐมภูมิ')):
    beyond_data, adding_routes_means_something = False, False
    collected_by_user = {3: True, 4: False}
    right = {1: 'อนุมาน' if beyond_data else 'พรรณนา', 2: 'ปริมาณ' if adding_routes_means_something else 'คุณภาพ'}
    right |= {i: 'ปฐมภูมิ' if own else 'ทุติยภูมิ' for i, own in collected_by_user.items()}
    return ', '.join(str(i) for i in right if named[i - 1] != right[i]) or 'ไม่มี'
