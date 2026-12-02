"""Preserving map for the Primary 5 percent and quadrilateral word-problem papers.

Claims every question of the Salesian ป.5 word-problem finals 2/2565 (4709:
percent and unitary method) and 1/2565 (4715: perimeter and area of
quadrilaterals). Each has 20 multiple-choice items and two fill-ins, numbered
21-22 in the digest. Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-5/4709-5-2565-2-3.pdf'
B = 'mathematics/level/primary-5/4715-5-2565-1-3.pdf'


def main():
    files, claims = {}, []

    def add(slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary5-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], 'ป.5')
        units = files[path][1]
        uid = f'math.primary5.{key}'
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

    P, Q, U = ('percentages', 'ร้อยละ'), ('quadrilateral-area', 'พื้นที่รูปสี่เหลี่ยม'), ('unitary-method', 'บัญญัติไตรยางศ์')

    # 4709: percent, profit and loss, then the unitary method.
    add(*P, 'percent-of-amount', A, [1, 9])
    add(*P, 'percent-complement', A, [2, 7])
    add(*P, 'discount-loss', A, [3, 8, 22])
    add(*P, 'principal-plus-percent', A, [4])
    add(*P, 'profit-loss-price', A, [5, 6, 10, 21], ['profit_loss_price_p5'],
        'หากำไรหรือขาดทุนเป็นร้อยละของราคาทุน แล้วบวกหรือลบกับราคาทุนเพื่อหาราคาขาย')
    add(*P, 'rate-from-two-amounts', A, [11, 12, 13, 14], ['rate_from_two_amounts_p5'],
        'หาส่วนที่ลด กำไร หรือดอกเบี้ย แล้วเทียบกับราคาเดิมหรือเงินต้นเป็นร้อยละ')
    add(*U, 'direct-proportion', A, [15, 16, 17, 18, 20], ['how_many_for_money_p5', 'fuel_for_trip_p5'])
    add(*U, 'dozen-price-count', A, [19], ['dozen_price_count_p5'],
        'เปลี่ยนราคาต่อโหลเป็นราคาต่อชิ้น (1 โหล = 12 ชิ้น) แล้วหาจำนวนชิ้นที่ซื้อได้')

    # 4715: perimeter and area of quadrilaterals.
    add(*Q, 'adjacent-side-perimeter', B, [1, 2, 7, 21])
    add(*Q, 'rhombus-strip-perimeter', B, [3], ['rhombus_strip_perimeter_p5'],
        'นับด้านรอบนอกของรูปสี่เหลี่ยมขนมเปียกปูนที่ต่อกันเป็นแถว ไม่นับด้านที่ต่อชนกัน')
    add(*Q, 'trapezoid-perimeter', B, [4, 5], ['trapezoid_perimeter_p5'],
        'บวกความยาวด้านทั้งสี่ของรูปสี่เหลี่ยมคางหมู')
    add(*Q, 'four-equal-sides', B, [6, 8])
    add(*Q, 'diagonal-area', B, [9], ['rhombus_from_diagonals_p5', 'rhombus_kite_area_p5'],
        'พื้นที่รูปสี่เหลี่ยมขนมเปียกปูน = ½ × ผลคูณของความยาวเส้นทแยงมุม')
    add(*Q, 'base-height-area', B, [10, 11, 12, 14])
    add(*Q, 'unknown-dimension', B, [13, 17, 18, 19])
    add(*Q, 'related-dimensions', B, [15])
    add(*Q, 'repeated-area', B, [16, 22], ['repeated_quad_area_p5'])
    add(*Q, 'repeated-boundary', B, [20])

    assert len(claims) == len(set(claims)) == 44
    assert set(claims) == {(s, n) for s in (A, B) for n in range(1, 23)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
