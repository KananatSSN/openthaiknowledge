"""Preserving map for the Primary 2 division, measurement and story papers.

Claims every question of the Salesian ป.2 word-problem midterm 2/2565 (4166:
20 items, all three-choice) and the ป.2 word-problem final 1/2565 (4169: 20
items and one fill-in, numbered 21 in the digest). Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-2/4166-2-2565-2-3.pdf'
B = 'mathematics/level/primary-2/4169-2-2565-1-3.pdf'


def main():
    files, claims = {}, []

    def add(slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary2-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], 'ป.2')
        units = files[path][1]
        uid = f'math.primary2.{key}'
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

    AS, D, M = ('addition-subtraction', 'การบวกและการลบ'), ('division', 'การหาร'), ('measurement', 'การวัด')
    X, T = ('multiplication', 'การคูณ'), ('time', 'เวลา')

    # 4166: dividing, then length, weight and capacity stories.
    add(*D, 'equal-share', A, [1])
    add(*D, 'pack-count', A, [2, 3, 4, 5, 20], ['division_word_problem_p2'])
    add(*D, 'groups-and-leftover', A, [6, 7, 8, 9, 10], ['groups_and_leftover_p2'],
        'จัดเป็นกลุ่มละเท่า ๆ กันด้วยการหาร บอกจำนวนกลุ่มและเศษที่น้อยกว่าขนาดกลุ่ม')
    add(*AS, 'difference', A, [11, 15])
    add(*AS, 'combine', A, [12, 18])
    add(*AS, 'remaining', A, [13, 16])
    add(*M, 'round-trip-metres', A, [14])
    add(*AS, 'amount-before-selling', A, [17], ['amount_before_selling_p2'],
        'หาจำนวนเดิมโดยนำส่วนที่ขายหรือใช้ไปบวกกับส่วนที่เหลือ')
    add(*M, 'litres-to-fill', A, [19], ['litres_to_fill_p2'],
        'หาน้ำที่ต้องเติมโดยนำความจุลบด้วยน้ำที่มีอยู่')

    # 4169: three-digit add and subtract stories, multiplying, then time.
    add(*AS, 'comparison-amount', B, [1, 21])
    add(*AS, 'combine', B, [2, 3, 4, 5])
    add(*AS, 'remaining', B, [6, 7])
    add(*AS, 'difference', B, [8, 10])
    add(*M, 'litres-to-fill', B, [9])
    add(*X, 'equal-groups', B, [11, 12, 13, 14, 15, 16, 17, 20])
    add(*X, 'times-then-total', B, [18], ['times_then_total_p2'],
        'หาจำนวนที่เป็นกี่เท่าด้วยการคูณ แล้วบวกกับจำนวนเดิมเพื่อหาผลรวม')
    add(*T, 'elapsed-hours-minutes', B, [19], ['elapsed_hours_minutes_p2'],
        'นับชั่วโมงเต็มจากเวลาเริ่มแล้วนับนาทีที่เหลือจนถึงเวลาเลิก ตอบเป็นชั่วโมงและนาที')

    assert len(claims) == len(set(claims)) == 41
    assert set(claims) == {(A, n) for n in range(1, 21)} | {(B, n) for n in range(1, 22)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
