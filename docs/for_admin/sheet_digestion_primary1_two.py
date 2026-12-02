"""Preserving map for two Primary 1 add-and-subtract story midterms.

Claims every question of the Salesian ป.1 word-problem midterms 2/2565 (4008:
two-digit stories, 20 items) and 1/2565 (4014: one-digit stories, 20 items).
Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-1/4008-1-2565-2-3.pdf'
B = 'mathematics/level/primary-1/4014-1-2565-1-3.pdf'


def main():
    files, claims = {}, []

    def add(key, sheet, numbers, covered=(), statement=None):
        path = ROOT / 'otk/knowledge/math/primary1-word-problems.json'
        if path not in files:
            files[path] = ('โจทย์ปัญหา', json.loads(path.read_text())['units'], 'ป.1')
        units = files[path][1]
        uid = f'math.primary1.{key}'
        target = next((u for u in units if u['id'] == uid), None)
        if target is None:
            assert statement, uid
            target = dict(id=uid, kind='procedure', title=statement, statement=statement,
                          steps=['อ่านข้อมูลและเงื่อนไขที่กำหนด', statement, 'ตรวจทุกตัวเลือกและหน่วย'],
                          sources=[], covered_by=[])
            units.append(target)
        for n in numbers:
            source = {'sheet': sheet, 'item': n}
            claims.append((sheet, n))
            if source not in target['sources']:
                target['sources'].append(source)
        for k in covered:
            if 'math.' + k not in target['covered_by']:
                target['covered_by'].append('math.' + k)

    # 4008: two-digit stories.
    add('combine', A, [1, 2, 4, 9])
    add('amount-before-using', A, [3, 5, 10], ['amount_before_using_p1'],
        'หาจำนวนเดิมโดยนำส่วนที่ใช้หรือขายไปแล้วบวกกับส่วนที่ยังเหลือ')
    add('comparison-amount', A, [6, 7])
    add('multi-dozen', A, [8])
    add('remaining', A, [11, 12, 15])
    add('difference', A, [13, 17, 19])
    add('more-needed', A, [14])
    add('missing-part', A, [16, 18])
    add('age-years-ago', A, [20], ['age_years_ago_p1'],
        'หาอายุเมื่อหลายปีที่แล้วโดยนำอายุปัจจุบันลบด้วยจำนวนปี')

    # 4014: one-digit stories.
    add('comparison-amount', B, [1])
    add('combine', B, [2, 3, 4, 5, 6, 7, 8, 9, 10])
    add('remaining', B, [11, 14, 18, 20])
    add('missing-part', B, [12, 19])
    add('difference', B, [13, 16, 17])
    add('more-needed', B, [15])

    assert len(claims) == len(set(claims)) == 40
    assert set(claims) == {(s, n) for s in (A, B) for n in range(1, 21)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
