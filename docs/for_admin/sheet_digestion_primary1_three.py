"""Preserving map for two more Primary 1 add-and-subtract story midterms.

Claims every question of the Salesian ป.1 word-problem midterms 1/2564 (4002:
one-digit stories, 20 items) and 2/2564 (3996: two-digit stories, 20 items).
Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-1/4002-1-2564-1-3.pdf'
B = 'mathematics/level/primary-1/3996-1-2564-2-3.pdf'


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

    # 4002: one-digit stories.
    add('combine', A, [1, 3, 4, 5, 6, 8, 9, 10])
    add('amount-before-using', A, [2])
    add('more-needed', A, [7])
    add('missing-part', A, [11, 19])
    add('remaining', A, [12, 13, 15, 16, 17, 18])
    add('comparison-amount', A, [14])
    add('difference', A, [20])

    # 3996: two-digit stories.
    add('combine', B, [1, 3, 6, 8, 9, 10])
    add('twin-ages-total', B, [2], ['twin_ages_total_p1'],
        'ฝาแฝดอายุเท่ากัน หาอายุรวมโดยบวกอายุของคนหนึ่งสองครั้ง')
    add('one-dozen-and-more', B, [4], ['one_dozen_and_more_p1'],
        'เปลี่ยน 1 โหลเป็น 12 แล้วบวกหรือลบกับจำนวนสองหลัก')
    add('amount-before-using', B, [5, 7])
    add('difference', B, [11, 13, 14, 18])
    add('remaining', B, [12, 17, 20])
    add('more-needed', B, [15, 19])
    add('comparison-amount', B, [16])

    assert len(claims) == len(set(claims)) == 40
    assert set(claims) == {(s, n) for s in (A, B) for n in range(1, 21)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
