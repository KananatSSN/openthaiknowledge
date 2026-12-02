"""Preserving map for two Primary 4 word-problem finals.

Claims every question of the Salesian ป.4 word-problem finals 2/2565 (4527:
time and multi-step money stories) and 1/2565 (4533: large-number operations
and rectangles). Each has 20 multiple-choice items and two fill-ins, numbered
21-22 in the digest. Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-4/4527-4-2565-2-3.pdf'
B = 'mathematics/level/primary-4/4533-4-2565-1-3.pdf'


def main():
    files, claims = {}, []

    def add(slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary4-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], 'ป.4')
        units = files[path][1]
        uid = f'math.primary4.{key}'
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

    T, MS = ('time', 'เวลา'), ('multi-step', 'โจทย์ปัญหาระคน')
    AS, X = ('addition-subtraction', 'การบวกและการลบ'), ('multiplication', 'การคูณยาว')
    D, R = ('division', 'การหาร'), ('rectangles', 'สี่เหลี่ยมมุมฉาก')

    # 4527: time, then multi-step money stories.
    add(*T, 'elapsed-clock-time', A, [1, 7, 8, 9])
    add(*T, 'monthly-reading-duration', A, [2, 21])
    add(*T, 'age-year-month-difference', A, [3, 6])
    add(*T, 'tasks-in-hours', A, [4], ['tasks_in_hours_p4'],
        'เปลี่ยนชั่วโมงเป็นนาที แล้วหารด้วยเวลาที่ใช้ทำงานหนึ่งชิ้น')
    add(*T, 'end-time-after-duration', A, [5, 10], ['end_time_after_duration_p4'],
        'บวกชั่วโมงและนาทีของระยะเวลาเข้ากับเวลาเริ่ม เมื่อนาทีครบ 60 ให้ทดเป็น 1 ชั่วโมง')
    add(*MS, 'pack-sales', A, [11, 12, 17, 18], ['pack_then_sell_p4'])
    add(*MS, 'production-remaining', A, [13, 16, 20, 22])
    add(*MS, 'two-balance-changes', A, [14, 15], ['two_step_word_problem_p4', 'addsub_word_large_p4'],
        'ทำการบวกและการลบตามลำดับเหตุการณ์ที่เงินหรือของเพิ่มขึ้นและลดลง')
    add(*MS, 'sum-then-share', A, [19], ['two_step_word_problem_p4'],
        'รวมปริมาณทั้งหมดก่อน แล้วหารเพื่อหาส่วนละเท่า ๆ กันหรือราคาต่อหน่วย')

    # 4533: large-number operations, then rectangles.
    add(*AS, 'large-addsub-word', B, [1], ['addsub_word_large_p4'],
        'บวกหรือลบจำนวนนับที่มากกว่า 100,000 ตามเรื่องราวในโจทย์')
    add(*MS, 'sum-three-investments', B, [2])
    add(*AS, 'total-less-two-parts', B, [3, 4, 5], ['budget_left_p4'],
        'นำจำนวนทั้งหมดลบด้วยสองส่วนที่ใช้หรือรู้แล้ว เพื่อหาส่วนที่เหลือ')
    add(*X, 'multiplication-word', B, [6, 7, 8, 9, 10, 11], ['boxes_total_p4'],
        'หาจำนวนทั้งหมดของหลายกลุ่มที่เท่ากันด้วยการคูณ')
    add(*D, 'division-word', B, [12, 13, 14, 15], ['share_large_p4', 'full_trays_p4'],
        'แบ่งเท่า ๆ กันหรือจัดเป็นกลุ่มละเท่า ๆ กันด้วยการหาร บอกผลหารและเศษ')
    add(*R, 'rectangle-perimeter-area', B, [16, 17, 18, 19, 20, 22],
        ['rectangle_area_perimeter', 'rectangle_word_problem_p4'],
        'ความยาวรอบรูปสี่เหลี่ยมมุมฉาก = 2 × (กว้าง + ยาว) และพื้นที่ = กว้าง × ยาว')
    add(*MS, 'pack-sales', B, [21])

    assert len(claims) == len(set(claims)) == 44
    assert set(claims) == {(s, n) for s in (A, B) for n in range(1, 23)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
