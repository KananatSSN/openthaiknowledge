"""Preserving map for the Primary 3 weight, capacity and add-subtract story papers.

Claims every question of the Salesian ป.3 word-problem final 1/2565 (4351: 20
multiple-choice items and two fill-ins, numbered 21-22 in the digest) and the
ป.3 word-problem paper 2/2567 (4360: 20 items). Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-3/4351-3-2565-1-3.pdf'
B = 'mathematics/level/primary-3/4360-3-2567-2-3.pdf'


def main():
    files, claims = {}, []

    def add(slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary3-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], 'ป.3')
        units = files[path][1]
        uid = f'math.primary3.{key}'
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

    # 4351: weight, capacity, multiplying and dividing stories.
    add('measurement', 'การวัด', 'mixed-weight-result', A, [1, 4, 5], ['mixed_weight_result_p3'],
        'บวกหรือลบน้ำหนักกิโลกรัมกับกรัมโดยทดหรือกระจาย 1 กิโลกรัม = 1,000 กรัม แล้วตอบเป็นหน่วยผสม')
    add('measurement', 'การวัด', 'khit-gram-kilogram', A, [2, 3], ['khit_gram_total_p3'],
        'เปลี่ยนขีดเป็นกรัม (1 ขีด = 100 กรัม) หรือกิโลกรัมเป็นขีด (1 กิโลกรัม = 10 ขีด) ก่อนรวมหรือหาผลต่าง')
    add('volume-capacity', 'ปริมาตรและความจุ', 'mixed-capacity-sum', A, [6, 9], ['mixed_capacity_sum_p3'],
        'รวมปริมาตรลิตรกับมิลลิลิตร ทดมิลลิลิตรที่เกิน 1,000 เป็น 1 ลิตร แล้วตอบเป็นลิตรและมิลลิลิตร')
    add('volume-capacity', 'ปริมาตรและความจุ', 'capacity-top-up', A, [7, 8, 10, 21], ['capacity_top_up_p3'],
        'หาปริมาตรที่ยังขาดหรือที่เหลือโดยลบลิตรมิลลิลิตร กระจาย 1 ลิตรเป็น 1,000 มิลลิลิตรเมื่อจำเป็น '
        'และเปลี่ยน "ลิตรครึ่ง" เป็น 500 มิลลิลิตร')
    add('multiplication', 'การคูณ', 'equal-group-total', A, [11, 12, 13, 14, 22])
    add('multiplication', 'การคูณ', 'multiplicative-comparison', A, [15], ['times_as_much_p3'])
    add('division', 'การหาร', 'equal-sharing', A, [16, 17, 18, 19, 20])

    # 4360: large-number add and subtract stories, then mixed lengths.
    add('addition-subtraction', 'การบวกและการลบ', 'add-large-stories', B, [1, 4])
    add('addition-subtraction', 'การบวกและการลบ', 'large-comparison-amount', B, [2, 3, 5])
    add('addition-subtraction', 'การบวกและการลบ', 'subtract-large-stories', B, [6, 8, 9, 10])
    add('addition-subtraction', 'การบวกและการลบ', 'which-larger-by-how-much', B, [7],
        ['which_larger_by_how_much_p3'],
        'ลบจำนวนมากด้วยจำนวนน้อย แล้วบอกทั้งสิ่งที่มากกว่าและผลต่าง โดยกระจายหลักให้ถูกต้อง')
    add('addition-subtraction', 'การบวกและการลบ', 'large-sequential-expenses', B, [11])
    add('addition-subtraction', 'การบวกและการลบ', 'income-then-expense', B, [12, 13, 15],
        ['income_then_expense_p3'],
        'แยกส่วนที่ได้เพิ่มกับส่วนที่จ่ายหรือขายออก แล้วบวกและลบตามลำดับเหตุการณ์')
    add('addition-subtraction', 'การบวกและการลบ', 'cheaper-then-total', B, [14], ['cheaper_then_total_p3'],
        'หาราคาสิ่งที่สองจากคำว่าถูกกว่าหรือแพงกว่าก่อน แล้วรวมราคาทั้งสองสิ่ง')
    add('measurement', 'การวัด', 'mixed-length-result', B, [16, 17, 18, 19, 20])

    assert len(claims) == len(set(claims)) == 42
    assert set(claims) == ({(A, n) for n in range(1, 23)} | {(B, n) for n in range(1, 21)})
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
