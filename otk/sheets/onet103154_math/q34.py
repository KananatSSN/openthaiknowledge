"""ข้อ 34 — A decision based on statistics rests on data, information and news; a belief is not part of it: option 4.

``items`` maps each option to whether it can be checked against observation. The answer names the options that are not.
``check`` takes the evidence away and names what is left."""
ITEMS = (('ข้อมูล', True), ('สารสนเทศ', True), ('ข่าวสาร', True), ('ความเชื่อ', False))
PARAMS = {'items': ITEMS}
ANSWER = 'ความเชื่อ'
VARIANTS = [{'items': (*ITEMS[:2], ('ความรู้สึกส่วนตัว', False), ITEMS[3])}, {'items': ITEMS[:3]}]


def solve(items=ITEMS):
    return ', '.join(name for name, observed in items if not observed) or 'ไม่มี'


def check(items=ITEMS):
    evidence = {name for name, observed in items if observed}
    return ', '.join(name for name, _ in items if name not in evidence) or 'ไม่มี'
