"""Preserving map for the Primary 2 three-digit story and division papers.

Claims every question of the Salesian ป.2 word-problem midterm 1/2565 (4172:
20 three-choice items) and final 2/2564 (4151: 20 three-choice items and a
five-part pictograph fill-in, digest items 21-25). Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-2/4172-2-2565-1-3.pdf'
B = 'mathematics/level/primary-2/4151-2-2564-2-3.pdf'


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
    MO, MX = ('money', 'เงิน'), ('mixed-operations', 'บวก ลบ คูณ หารระคน')
    P = ('pictograph', 'แผนภูมิรูปภาพ')

    # 4172: three-digit add and subtract stories.
    add(*AS, 'combine', A, [1, 2, 4, 5, 8, 9])
    add(*AS, 'comparison-amount', A, [3, 6, 14])
    add(*MO, 'payment', A, [7])
    add(*AS, 'amount-before-selling', A, [10])
    add(*AS, 'remaining', A, [11, 12, 16, 17, 20])
    add(*AS, 'difference', A, [13, 15, 19])
    add(*MO, 'price-after-discount', A, [18], ['price_after_discount_p2'],
        'ราคาที่จ่ายหลังลด = ราคาเดิม − ส่วนที่ลด และราคาเดิม = ราคาที่จ่าย + ส่วนที่ลด')

    # 4151: dividing, with and without a leftover, two-step stories and a pictograph.
    add(*D, 'pack-count', B, [1, 2, 3, 4, 5, 7, 8])
    add(*D, 'equal-share', B, [6])
    add(*D, 'quotient-remainder-story', B, [9, 12])
    add(*D, 'groups-and-leftover', B, [10, 11, 13, 14, 15])
    add(*MX, 'several-items-change', B, [16], ['mixed_ops_word_problem_p2'],
        'หาราคารวมของของหลายชิ้นด้วยการคูณ แล้วนำเงินที่จ่ายลบด้วยราคารวมเพื่อหาเงินทอน')
    add(*D, 'pool-then-pack', B, [17], ['pool_then_pack_p2'],
        'รวมจำนวนของทุกกองก่อน แล้วหารด้วยจำนวนต่อถุงเพื่อหาจำนวนถุงที่เต็ม')
    add(*MX, 'two-balance-changes', B, [18])
    add(*MX, 'pack-sales', B, [19, 20])
    add(*P, 'pictograph-read', B, [21, 24])
    add(*P, 'pictograph-maximum', B, [22])
    add(*P, 'pictograph-difference', B, [23, 25])

    assert len(claims) == len(set(claims)) == 45
    assert set(claims) == {(A, n) for n in range(1, 21)} | {(B, n) for n in range(1, 26)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
