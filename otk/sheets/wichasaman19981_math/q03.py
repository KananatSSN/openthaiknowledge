"""ข้อ 3 — ชานม with ไอศกรีม forces ข้าวผัด, and ข้าวผัด forces both; only set 5 (พิซซา, น้ำเปล่า, ผลไม้) can meet all three rules.

Each menu is (mains, drinks, desserts). The answer lists the sets that work.
``check`` tests the rules in contrapositive form on every meal."""
from itertools import product

PARAMS = {'menus': (
    (('พิซซา',), ('น้ำอัดลม', 'น้ำเปล่า'), ('บัวลอย', 'ไอศกรีม')),
    (('สปาเกตตี', 'ก๋วยเตี๋ยว'), ('ชานม',), ('ไอศกรีม',)),
    (('ข้าวผัด',), ('ชานม', 'น้ำอัดลม'), ('ผลไม้', 'บัวลอย')),
    (('พิซซา', 'ก๋วยเตี๋ยว'), ('ชานม',), ('ผลไม้', 'ไอศกรีม')),
    (('ข้าวผัด', 'พิซซา'), ('น้ำเปล่า',), ('บัวลอย', 'ผลไม้')),
)}
ANSWER = 'ชุดที่ 5'
VARIANTS = [
    {'menus': ((('ข้าวผัด',), ('ชานม',), ('ไอศกรีม',)), (('พิซซา',), ('ชานม',), ('ผลไม้',)))},
    {'menus': ((('พิซซา',), ('น้ำเปล่า',), ('บัวลอย',)), (('สปาเกตตี',), ('ชานม',), ('ผลไม้', 'ไอศกรีม')))},
    {'menus': ((('ก๋วยเตี๋ยว',), ('น้ำเปล่า',), ('ไอศกรีม',)), (('สปาเกตตี',), ('น้ำเปล่า',), ('ผลไม้',)))},
]


def solve(menus=PARAMS['menus']):
    def ok(main, drink, sweet):
        return ((main != 'พิซซา' or sweet not in ('ไอศกรีม', 'บัวลอย'))
                and (drink == 'ชานม') == (main in ('ข้าวผัด', 'สปาเกตตี'))
                and (main == 'ข้าวผัด') == (drink == 'ชานม' and sweet == 'ไอศกรีม'))

    return '; '.join(f'ชุดที่ {i}' for i, m in enumerate(menus, 1) if any(ok(*meal) for meal in product(*m)))


def check(menus=PARAMS['menus']):
    out = []
    for i, m in enumerate(menus, 1):
        for main, drink, sweet in product(*m):
            broken = (main == 'พิซซา' and (sweet in ('ไอศกรีม', 'บัวลอย') or drink == 'ชานม')
                      or main == 'ก๋วยเตี๋ยว' and drink == 'ชานม'
                      or main == 'สปาเกตตี' and (drink != 'ชานม' or sweet == 'ไอศกรีม')
                      or main == 'ข้าวผัด' and (drink, sweet) != ('ชานม', 'ไอศกรีม'))
            if not broken:
                out.append(f'ชุดที่ {i}')
                break
    return '; '.join(out)
