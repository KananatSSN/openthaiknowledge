"""Preserving map for four more Salesian 2/2563 papers.

Claims every question of the ป.2 word-problem final (4139: 20 items and a
pictograph with five parts, numbered 21-25), the ป.4 word-problem final (4503:
20 items and fill-ins 21-22), the ป.5 word-problem final (4685: 20 items and
fill-ins 21-22) and the ป.6 concept midterm (4871: 20 items). 4871 item 4 has
a wrong printed key; see the transcript. Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-2/4139-2-2563-2-3.pdf'
B = 'mathematics/level/primary-4/4503-4-2563-2-3.pdf'
C = 'mathematics/level/primary-5/4685-5-2563-2-3.pdf'
D = 'mathematics/level/primary-6/4871-6-2563-2-2.pdf'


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
        if slug == 'polygons':
            # ป.6 has no registry topic for polygon perimeters and angles yet.
            target['new_topic'] = True
        for n in numbers:
            source = {'sheet': sheet, 'item': n}
            claims.append((sheet, n))
            if source not in target['sources']:
                target['sources'].append(source)
        for k in covered:
            if 'math.' + k not in target['covered_by']:
                target['covered_by'].append('math.' + k)

    D2, M2, PG2 = (2, 'division', 'การหาร'), (2, 'money', 'เงิน'), (2, 'pictograph', 'แผนภูมิรูปภาพ')
    AS2 = (2, 'addition-subtraction', 'การบวกและการลบ')
    T4, M4 = (4, 'time', 'เวลา'), (4, 'multi-step', 'โจทย์ปัญหาระคน')
    PC5, U5 = (5, 'percentages', 'ร้อยละ'), (5, 'unitary-method', 'บัญญัติไตรยางศ์')
    TR6, TA6 = (6, 'triangles', 'ชนิดของรูปสามเหลี่ยม'), (6, 'triangle-area', 'พื้นที่รูปสามเหลี่ยม')
    CI6, PO6 = (6, 'circles', 'วงกลม'), (6, 'polygons', 'รูปหลายเหลี่ยม')

    # 4139 (ป.2): dividing with and without remainders, two-step stories, a pictograph.
    add(*D2, 'pack-count', A, [1, 2, 3, 4, 6, 7])
    add(*D2, 'equal-share', A, [5, 8])
    add(*D2, 'quotient-remainder-story', A, [9, 10, 11, 12, 13, 14, 15])
    add(*M2, 'purchase-from-balance', A, [16])
    add(*AS2, 'spend-then-earn', A, [17], ['add_sub_mixed_word_problem'],
        'ทำทีละขั้นตามเรื่อง: จ่ายไปให้ลบ ได้มาให้บวก')
    add(*M2, 'two-expenses-left', A, [18], ['money_left_two_buys_p3'],
        'รวมค่าใช้จ่ายทั้งสองอย่าง แล้วลบออกจากเงินที่มี')
    add(*D2, 'give-each-remaining', A, [19], ['two_step_word_problem_p3'],
        'หาจำนวนที่แจกไปด้วยการคูณ แล้วลบออกจากจำนวนที่มี')
    add(*D2, 'pack-then-sell', A, [20], ['grouped_sales_p2'],
        'หาจำนวนถุงด้วยการหาร แล้วคูณกับราคาต่อถุง')
    add(*PG2, 'pictograph-read', A, [21, 22])
    add(*PG2, 'pictograph-maximum', A, [23])
    add(*PG2, 'pictograph-matching', A, [24])
    add(*PG2, 'pictograph-difference', A, [25])

    # 4503 (ป.4): time stories, then large-number multi-step stories.
    add(*T4, 'add-durations', B, [1])
    add(*T4, 'age-year-month-difference', B, [2, 6])
    add(*T4, 'minute-duration-conversion', B, [3])
    add(*T4, 'end-time-after-duration', B, [4])
    add(*T4, 'hours-to-days', B, [5], ['time_units_p4'],
        'รวมชั่วโมง แล้วเปลี่ยนเป็นวันและชั่วโมงโดยหารด้วย 24')
    add(*T4, 'elapsed-clock-time', B, [7, 8])
    add(*T4, 'repeated-duration', B, [9, 21], ['repeated_duration_p4'],
        'คูณแต่ละหน่วยด้วยจำนวนครั้ง แล้วทดหน่วยย่อยเป็นหน่วยใหญ่ (60 นาที หรือ 30 วัน)')
    add(*T4, 'average-task-duration', B, [10])
    add(*M4, 'sum-three-investments', B, [11])
    add(*M4, 'balance-two-expenses', B, [12, 15, 17])
    add(*M4, 'remaining-share-sentence', B, [13])
    add(*M4, 'product-plus-fee', B, [14])
    add(*M4, 'set-price-total', B, [16], ['two_step_word_problem_p4'],
        'รวมราคาของหนึ่งชุดก่อน แล้วคูณด้วยจำนวนชุด')
    add(*M4, 'production-remaining', B, [18])
    add(*M4, 'regroup-packs', B, [19])
    add(*M4, 'sum-then-share', B, [20])
    add(*M4, 'unit-rate-scale', B, [22], ['unit_price_p5', 'rate_word_problem_p5'],
        'หาราคาต่อหนึ่งหน่วยก่อน แล้วคูณด้วยจำนวนที่ต้องการ')

    # 4685 (ป.5): percent stories, then proportion stories.
    add(*PC5, 'percent-of-amount', C, [1, 3, 4, 7, 8, 11, 21])
    add(*PC5, 'discount-loss', C, [2, 5, 9, 22])
    add(*PC5, 'principal-plus-percent', C, [6, 10])
    add(*PC5, 'find-percent-from-part', C, [12])
    add(*PC5, 'rate-from-two-amounts', C, [13, 14])
    add(*U5, 'direct-proportion', C, [15, 16, 17, 18, 19, 20])

    # 4871 (ป.6): kinds of triangle, perimeter and area, polygons, circles.
    add(*TR6, 'classify-by-angles', D, [1], ['classify_triangle_by_angle', 'triangle_missing_angle'],
        'หามุมที่สามจากผลบวกของมุมภายในเท่ากับ 180 องศา แล้วบอกชนิดของรูปสามเหลี่ยมตามมุม')
    add(*TR6, 'isosceles-parts', D, [2, 3], ['triangle_facts_p6', 'classify_by_sides_p6'],
        'รูปสามเหลี่ยมหน้าจั่วมีด้านประกอบมุมยอดยาวเท่ากัน มุมที่ฐานเท่ากัน และส่วนสูงตั้งฉากกับฐาน')
    add(*TR6, 'triangle-kind-statements', D, [4], ['triangle_facts_p6'],
        'ตรวจข้อความเกี่ยวกับชนิดของรูปสามเหลี่ยมทั้งตามด้านและตามมุม')
    add(*TA6, 'triangle-perimeter', D, [5, 6], ['isosceles_side_from_perimeter_p6'],
        'ความยาวรอบรูปคือผลบวกของด้านทั้งสาม หาด้านที่ไม่รู้จากความยาวรอบรูป')
    add(*TA6, 'area-from-base-height', D, [7], ['triangle_area', 'triangle_area_word_p6'],
        'พื้นที่รูปสามเหลี่ยม = 1/2 × ฐาน × สูง')
    add(*TA6, 'base-from-area', D, [8], ['triangle_missing_side_p6'],
        'ฐาน = พื้นที่ × 2 ÷ ความสูง')
    add(*PO6, 'reshape-wire-perimeter', D, [9], [],
        'ลวดเดิมยาวเท่าความยาวรอบรูปเดิม เมื่อดัดเป็นรูปใหม่ ความยาวรอบรูปเท่าเดิม')
    add(*PO6, 'rhombus-area-from-perimeter', D, [10], ['parallelogram_area'],
        'หาความยาวด้านจากความยาวรอบรูปหารด้วย 4 แล้วคูณกับความสูง')
    add(*PO6, 'largest-quadrilateral-area', D, [11], ['largest_quadrilateral_area_p5'],
        'คำนวณพื้นที่ของแต่ละรูปด้วยสูตรของรูปนั้นแล้วเปรียบเทียบ')
    add(*PO6, 'regular-polygon-perimeter', D, [12], [],
        'ความยาวรอบรูปของรูปหลายเหลี่ยมด้านเท่า = ความยาวด้าน × จำนวนด้าน')
    add(*PO6, 'polygon-angle-parts', D, [13, 14], [],
        'แบ่งรูปหลายเหลี่ยมเป็นรูปสามเหลี่ยมด้วยเส้นทแยงมุม แล้วใช้ผลบวกมุมภายใน 180 องศาหามุมที่ถาม')
    add(*CI6, 'circle-parts', D, [15, 16], ['circle_parts', 'radius_diameter_p6'],
        'บอกส่วนต่าง ๆ ของวงกลม: รัศมี เส้นผ่านศูนย์กลาง เส้นรอบวง และคอร์ด')
    add(*CI6, 'semicircle-perimeter', D, [17], ['semicircle_perimeter_p6'],
        'ความยาวรอบรูปครึ่งวงกลม = ครึ่งหนึ่งของเส้นรอบวง + เส้นผ่านศูนย์กลาง')
    add(*CI6, 'radius-scaling', D, [18], [],
        'เส้นรอบวงแปรผันตามรัศมี รัศมีครึ่งหนึ่ง เส้นรอบวงก็ครึ่งหนึ่ง')
    add(*CI6, 'circle-area', D, [19, 20], ['circle_area_circumference', 'circle_word_problem_p6'],
        'พื้นที่วงกลม = 3.14 × รัศมี × รัศมี (หารเส้นผ่านศูนย์กลางด้วย 2 ก่อน)')

    expected = ({(A, n) for n in range(1, 26)} | {(B, n) for n in range(1, 23)}
                | {(C, n) for n in range(1, 23)} | {(D, n) for n in range(1, 21)})
    assert len(claims) == len(set(claims)) == len(expected) == 89
    assert set(claims) == expected
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
