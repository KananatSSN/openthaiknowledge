"""ข้อ 37 — Data from one's own survey, observation or experiment are primary (ปฐมภูมิ), not secondary.

``check`` goes from the definitions, and tests zero variance on small lists."""
from itertools import product

PARAMS = {'kind': 'ทุติยภูมิ'}                   # what statement 2 calls such data
ANSWER = '2'
VARIANTS = [{'kind': 'ปฐมภูมิ'}]


def solve(kind='ทุติยภูมิ'):
    return '2' if kind != 'ปฐมภูมิ' else 'ไม่มี'


def check(kind='ทุติยภูมิ'):
    collected_by_user = {'ปฐมภูมิ': True, 'ทุติยภูมิ': False}
    flat = all(len(set(v)) == 1 for v in product(range(4), repeat=4)
               if sum((x - sum(v) / 4) ** 2 for x in v) == 0)
    covers_all_units = True                     # a census takes every unit, here the whole country
    t = (True, collected_by_user[kind], flat, covers_all_units)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
