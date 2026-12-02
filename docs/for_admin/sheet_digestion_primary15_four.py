"""Preserving map for two Primary 1 and two Primary 5 Salesian word-problem papers.

Claims every question of the ป.1 finals 1/2563 (3987: 20 items and a fill-in,
digest item 21; 3990: 20 items), the ป.5 final 1/2564 (4706: fractions and
decimal measures, 20 items) and the ป.5 final 2/2564 (4697: percent and the
unitary method, 20 items and two fill-ins, digest items 21-22). Re-runnable and
idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-1/3987-1-2563-1-3.pdf'
B = 'mathematics/level/primary-1/3990-1-2563-1-3.pdf'
C = 'mathematics/level/primary-5/4706-5-2564-1-3.pdf'
D = 'mathematics/level/primary-5/4697-5-2564-2-3.pdf'


def main():
    files, claims = {}, []

    def add(grade, slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary{grade}-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], f'ป.{grade}')
        units = files[path][1]
        uid = f'math.primary{grade}.{key}'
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

    W1 = (1, 'word-problems', 'โจทย์ปัญหา')
    FS5, LW5 = (5, 'fraction-stories-batch11', 'โจทย์ปัญหาเศษส่วน'), (5, 'length-weight-batch11', 'ความยาวและน้ำหนัก')
    P5, U5 = (5, 'percentages', 'ร้อยละ'), (5, 'unitary-method', 'บัญญัติไตรยางศ์')

    # 3987: stories to 20.
    add(*W1, 'combine', A, [1, 2, 3, 4, 6, 8, 9, 10, 21])
    add(*W1, 'comparison-amount', A, [5, 7, 14])
    add(*W1, 'remaining', A, [11, 12, 15, 17, 19, 20])
    add(*W1, 'difference', A, [13])
    add(*W1, 'missing-part', A, [16])
    add(*W1, 'more-needed', A, [18])

    # 3990: stories to 10.
    add(*W1, 'combine', B, [1, 2, 5, 6, 7, 8, 10])
    add(*W1, 'comparison-amount', B, [3, 4])
    add(*W1, 'amount-before-using', B, [9])
    add(*W1, 'remaining', B, [11, 12, 13, 16, 17, 20])
    add(*W1, 'missing-part', B, [14])
    add(*W1, 'difference', B, [15, 18])
    add(*W1, 'more-needed', B, [19])

    # 4706: fraction stories, then decimal lengths and weights.
    add(*FS5, 'fraction-story-addsub', C, [1, 2, 3, 4, 6])
    add(*FS5, 'fraction-batch-count', C, [5, 10])
    add(*FS5, 'fraction-remaining-stories', C, [7, 8, 9, 12])
    add(*FS5, 'fraction-then-share', C, [11])
    add(*LW5, 'decimal-length-sum-smaller-unit', C, [13, 14, 15, 16, 17, 19])
    add(*LW5, 'mixed-weight-remaining-kg', C, [18])
    add(*LW5, 'related-weights-chain', C, [20], ['related_weights_chain_p5'],
        'เปลี่ยนขีดเป็นกิโลกรัม หาน้ำหนักแต่ละสิ่งตามลำดับความสัมพันธ์ แล้วรวมเฉพาะสิ่งที่ถาม')

    # 4697: percent, profit, loss and discount, then the unitary method.
    add(*P5, 'rate-from-two-amounts', D, [1, 2])
    add(*P5, 'principal-plus-percent', D, [3, 4])
    add(*P5, 'percent-of-amount', D, [5, 6, 7, 10, 13, 21])
    add(*P5, 'discount-loss', D, [8, 9, 11, 14])
    add(*P5, 'percent-complement', D, [12])
    add(*P5, 'profit-loss-price', D, [22])
    add(*U5, 'direct-proportion', D, [15, 16, 17, 18, 19, 20])

    assert len(claims) == len(set(claims)) == 83
    assert set(claims) == ({(A, n) for n in range(1, 22)} | {(B, n) for n in range(1, 21)}
                           | {(C, n) for n in range(1, 21)} | {(D, n) for n in range(1, 23)})
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
