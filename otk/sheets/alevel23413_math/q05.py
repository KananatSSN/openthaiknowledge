"""ข้อ 5 — Only อธินาถ has both 3 years of work and a degree in civil or mechanical engineering.

``check`` strikes out the people who miss a condition."""

PEOPLE = (('ตรีรัตน์', 'เครื่องกล', 0), ('ทวิกานต์', 'ไฟฟ้า', 5), ('อธินาถ', 'โยธา', 3))
PARAMS = {'years': 3, 'fields': ('โยธา', 'เครื่องกล')}
ANSWER = 'อธินาถ'
VARIANTS = [{'years': 0}, {'fields': ('โยธา', 'ไฟฟ้า')}, {'years': 5, 'fields': ('ไฟฟ้า',)}]


def solve(years=3, fields=('โยธา', 'เครื่องกล')):
    return ', '.join(name for name, field, worked in PEOPLE if worked >= years and field in fields)


def check(years=3, fields=('โยธา', 'เครื่องกล')):
    left = [name for name, _, _ in PEOPLE]
    for name, field, worked in PEOPLE:
        if worked < years or not set(fields) & {field}:
            left.remove(name)
    return ', '.join(left)
