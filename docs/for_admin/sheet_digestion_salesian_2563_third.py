"""Preserving map for a third set of four Salesian 2563 papers.

Claims every question of the ป.3 concept final 2/2563 (4322), the ป.4 concept
final 1/2563 (4510), the ป.5 word-problem final 2/2563 on volume (4688) and the
ป.6 word-problem midterm 2/2563 on shapes (4870); 20 items each.
Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-3/4322-3-2563-2-2.pdf'
B = 'mathematics/level/primary-4/4510-4-2563-1-2.pdf'
C = 'mathematics/level/primary-5/4688-5-2563-2-3.pdf'
D = 'mathematics/level/primary-6/4870-6-2563-2-3.pdf'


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

    MO3, D3, PT3 = (3, 'money', 'เงิน'), (3, 'division', 'การหาร'), (3, 'patterns', 'แบบรูป')
    MS3 = (3, 'multi-step', 'โจทย์ปัญหาระคน')
    AS4, M4, X4 = (4, 'addition-subtraction', 'การบวกและการลบ'), (4, 'multi-step', 'โจทย์ปัญหาระคน'), (4, 'multiplication', 'การคูณยาว')
    DV4, LA4, RE4 = (4, 'division', 'การหาร'), (4, 'lines-angles', 'เส้นตรงและมุม'), (4, 'rectangles', 'สี่เหลี่ยมมุมฉาก')
    VO5, QA5 = (5, 'volume', 'ปริมาตร'), (5, 'quadrilateral-area', 'พื้นที่รูปสี่เหลี่ยม')
    PA6, TA6, CI6, PO6 = (6, 'patterns', 'แบบรูป'), (6, 'triangle-area', 'พื้นที่รูปสามเหลี่ยม'), (6, 'circles', 'วงกลม'), (6, 'polygons', 'รูปหลายเหลี่ยม')

    # 4322 (ป.3): money with a decimal point, number patterns, two-step sentences.
    add(*MO3, 'denomination-total', A, [1])
    add(*MO3, 'baht-satang-notation', A, [2], ['baht_satang_p3'],
        'เขียนจำนวนเงินบาทและสตางค์ด้วยจุด: บาทอยู่หน้าจุด สตางค์สองหลักอยู่หลังจุด')
    add(*MO3, 'baht-satang-comparison', A, [3, 4], ['baht_satang_p3', 'compare_decimals'],
        'เปลี่ยนให้เป็นหน่วยเดียวกันก่อน (100 สตางค์ = 1 บาท) แล้วจึงเปรียบเทียบ')
    add(*MO3, 'satang-ledger-query', A, [5, 6])
    add(*MO3, 'subtract-baht-satang', A, [7])
    add(*D3, 'equal-sharing', A, [8])
    add(*PT3, 'constant-step-rule', A, [9, 10, 13])
    add(*PT3, 'constant-step-choice', A, [11])
    add(*PT3, 'repeating-nth-term', A, [12, 14, 15, 16])
    add(*MS3, 'two-step-sentence-story', A, [17, 18, 19, 20], ['two_step_sentence_p3'],
        'อ่านประโยคสัญลักษณ์ทีละขั้น (ในวงเล็บก่อน) แล้วเลือกเรื่องที่ทำตามขั้นเดียวกัน')

    # 4510 (ป.4): sentences for large-number stories, multiplicative patterns, reflex angles.
    add(*M4, 'story-for-sentence', B, [1, 2, 4], ['story_for_sentence_p4'],
        'ดูว่าการบวกหรือลบในประโยคสัญลักษณ์ตรงกับการกระทำในเรื่องใด')
    add(*AS4, 'large-addsub-sentence', B, [3, 5])
    add(*X4, 'multiplication-sentence', B, [6, 7, 8, 9], ['story_for_sentence_p4', 'boxes_total_p4'],
        'เมื่อมีหลายกลุ่มที่มีจำนวนเท่ากัน ให้เขียนเป็นการคูณจำนวนกลุ่มกับจำนวนในแต่ละกลุ่ม')
    add(*DV4, 'division-sentence', B, [10, 11, 12, 13], ['story_for_sentence_p4', 'share_large_p4'],
        'แบ่งเท่า ๆ กันหรือจัดเป็นกลุ่มละเท่า ๆ กัน ให้เขียนเป็นการหาร')
    add(*PA6, 'multiplicative-pattern', B, [14, 15, 16, 17], ['pattern_multiply_p6'],
        'หาว่าแต่ละจำนวนเป็นกี่เท่าของจำนวนก่อนหน้า (หรือถูกหารด้วยเท่าใด) แล้วใช้กฎนั้นต่อไป')
    add(*LA4, 'reflex-angle', B, [18, 20], ['angles_around_point_p4'],
        'มุมกลับ = 360 องศา − มุมที่กำหนด')
    add(*LA4, 'angle-less-right', B, [19])

    # 4688 (ป.5): box volume and capacity in cubic units and litres.
    add(*VO5, 'box-volume', C, [1, 2, 3, 4, 5, 6, 7, 10, 16, 19, 20])
    add(*VO5, 'litre-cubic-conversion', C, [8, 9])
    add(*VO5, 'repeated-box-volume', C, [11, 12, 13, 17])
    add(*VO5, 'partial-fill-litres', C, [14, 15], ['partial_fill_litres_p5'],
        'ใช้ความสูงของน้ำคูณความกว้างและความยาว แล้วหารด้วย 1,000 เพื่อได้ลิตร')
    add(*VO5, 'boxes-for-liquid', C, [18])

    # 4870 (ป.6): triangle, quadrilateral and circle measurement stories.
    add(*TA6, 'rectangle-minus-triangle', D, [1], ['rectangle_minus_triangle_p6'],
        'พื้นที่ที่ตัดทิ้ง = พื้นที่รูปสี่เหลี่ยม − พื้นที่รูปสามเหลี่ยมที่ตัดออก')
    add(*TA6, 'right-triangle-area', D, [2, 5], ['right_triangle_area_p6'],
        'พื้นที่รูปสามเหลี่ยมมุมฉาก = 1/2 × ด้านประกอบมุมฉากด้านหนึ่ง × อีกด้านหนึ่ง')
    add(*TA6, 'triangle-perimeter', D, [3, 4])
    add(*RE4, 'rectangle-opposite-side', D, [6, 7])
    add(*RE4, 'rectangle-perimeter-area', D, [8])
    add(*QA5, 'diagonal-area', D, [9])
    add(*PO6, 'composite-rectangles-area', D, [10], ['composite_area_p6'],
        'แบ่งรูปเป็นสี่เหลี่ยมมุมฉากหลายส่วน หาพื้นที่แต่ละส่วนแล้วรวมกัน')
    add(*QA5, 'repeated-area', D, [11])
    add(*CI6, 'circle-area', D, [12, 14])
    add(*CI6, 'semicircle-area', D, [13], ['semicircle_area_p6'],
        'พื้นที่ครึ่งวงกลม = ครึ่งหนึ่งของ π × รัศมี × รัศมี')
    add(*CI6, 'wheel-distance', D, [15], ['wheel_turns_p6'],
        'ล้อหมุนหนึ่งรอบได้ระยะเท่าเส้นรอบวง คูณด้วยจำนวนรอบแล้วเปลี่ยนหน่วย')
    add(*CI6, 'circumference-distance', D, [16, 19, 20], ['circumference_from_diameter_p6', 'circle_word_problem_p6'],
        'เส้นรอบวง = 2 × π × รัศมี คูณด้วยจำนวนรอบหรือจำนวนชั้น')
    add(*CI6, 'radius-from-circumference', D, [17], ['circle_radius_from_circumference'],
        'เส้นผ่านศูนย์กลาง = เส้นรอบวง ÷ π')
    add(*CI6, 'semicircle-perimeter', D, [18])

    expected = {(s, n) for s in (A, B, C, D) for n in range(1, 21)}
    assert len(claims) == len(set(claims)) == len(expected) == 80
    assert set(claims) == expected
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
