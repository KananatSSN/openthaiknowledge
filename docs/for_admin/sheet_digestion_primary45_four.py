"""Preserving map for four Primary 4 and 5 Salesian word-problem midterms.

Claims every question of the ป.4 papers 2/2565 (4530: fractions and decimals)
and 1/2565 (4536: large numbers, ×, ÷), and the ป.5 papers 1/2565 (4718:
fractions, decimal lengths and weights) and 2/2565 (4712: volume, percent as
decimals). Each has 20 multiple-choice items. Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
P4A = 'mathematics/level/primary-4/4530-4-2565-2-3.pdf'
P4B = 'mathematics/level/primary-4/4536-4-2565-1-3.pdf'
P5A = 'mathematics/level/primary-5/4718-5-2565-1-3.pdf'
P5B = 'mathematics/level/primary-5/4712-5-2565-2-3.pdf'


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

    F4, DE4 = (4, 'fractions', 'เศษส่วน'), (4, 'decimals', 'ทศนิยม')
    AS4, X4, D4 = (4, 'addition-subtraction', 'การบวกและการลบ'), (4, 'multiplication', 'การคูณยาว'), (4, 'division', 'การหาร')
    FS5, LW5 = (5, 'fraction-stories-batch11', 'โจทย์ปัญหาเศษส่วน'), (5, 'length-weight-batch11', 'ความยาวและน้ำหนัก')
    DA5, V5, P5 = (5, 'decimal-arithmetic', 'ทศนิยม'), (5, 'volume', 'ปริมาตร'), (5, 'percentages', 'ร้อยละ')

    # 4530: fraction stories, then decimal stories.
    add(*F4, 'fraction-story-addsub', P4A, [1, 2, 3, 4, 5, 6, 7, 9],
        ['fraction_word_problem_p4', 'fraction_addsub_multiple_p4'],
        'บวกหรือลบเศษส่วน ถ้าตัวส่วนไม่เท่ากันให้ทำตัวส่วนให้เท่ากันก่อน แล้วบวกหรือลบตัวเศษ')
    add(*F4, 'fraction-three-step', P4A, [8, 10], ['fraction_three_step_p4'],
        'ตัวส่วนเท่ากัน บวกและลบตัวเศษตามลำดับเหตุการณ์ทีละขั้น ตัวส่วนคงเดิม')
    add(*DE4, 'decimal-story-addsub', P4A, [11, 13, 15, 16, 17, 19], ['decimal_word_problem_p4'],
        'ตั้งจุดทศนิยมให้ตรงกัน แล้วบวกหรือลบตามเรื่องราว')
    add(*DE4, 'decimal-two-step', P4A, [12, 18, 20], ['decimal_two_step_word_p4'],
        'บวกหรือลบทศนิยมสองขั้นตอนขึ้นไป เช่น รวมหลายจำนวน หรือหักค่าใช้จ่ายหลายรายการ')
    add(*DE4, 'decimal-related-total', P4A, [14], ['decimal_related_total_p4'],
        'หาจำนวนของคนที่สองจากคำว่ามากกว่าหรือน้อยกว่า แล้วรวมกับจำนวนของคนแรก')

    # 4536: large add and subtract, long multiplication, long division.
    add(*AS4, 'large-addsub-word', P4B, list(range(1, 11)))
    add(*X4, 'multiplication-word', P4B, [11, 12, 13, 14, 15])
    add(*D4, 'division-word', P4B, [16, 17, 18, 19, 20])

    # 4718: fraction stories, then decimal lengths and weights.
    add(*FS5, 'fraction-batch-count', P5A, [1, 7])
    add(*FS5, 'fraction-remaining-stories', P5A, [2])
    add(*FS5, 'fraction-story-addsub', P5A, [3, 4, 5, 8, 9])
    add(*FS5, 'fraction-story-product', P5A, [6, 10, 11])
    add(*FS5, 'fraction-then-share', P5A, [12], ['fraction_of_amount_p5', 'reserve_fraction_daily_budget_p5'],
        'หาเศษส่วนของจำนวนทั้งหมดก่อน แล้วหารแบ่งให้แต่ละคนเท่า ๆ กัน')
    add(*LW5, 'smaller-to-decimal-unit', P5A, [13, 14, 18])
    add(*LW5, 'third-piece-metres', P5A, [15], ['two_cuts_metres_to_cm_p5', 'measure_decimal_word_p5'],
        'เปลี่ยนความยาวทุกท่อนเป็นหน่วยเดียวกัน แล้วนำความยาวทั้งหมดลบด้วยท่อนที่รู้')
    add(*LW5, 'decimal-length-sum-smaller-unit', P5A, [16])
    add(*LW5, 'khit-grams-sum-kg', P5A, [17, 19])
    add(*DA5, 'decimal-product', P5A, [20])

    # 4712: volume of boxes, then percent and decimals.
    add(*V5, 'box-volume', P5B, [1, 2, 8], ['rectangular_prism_volume', 'volume_capacity_p5'],
        'ปริมาตรทรงสี่เหลี่ยมมุมฉาก = กว้าง × ยาว × สูง')
    add(*V5, 'boxes-for-liquid', P5B, [3], ['boxes_for_liquid_p5'],
        'เปลี่ยนลิตรเป็นลูกบาศก์เซนติเมตร หารด้วยปริมาตรกล่อง และใช้กล่องเพิ่มถ้ามีเศษ')
    add(*V5, 'base-area-volume', P5B, [4], ['rectangular_prism_volume'],
        'ปริมาตร = พื้นที่ฐาน × ความสูง')
    add(*V5, 'repeated-box-volume', P5B, [5], ['rectangular_prism_volume'],
        'หาปริมาตรหนึ่งชิ้น แล้วคูณด้วยจำนวนชิ้น')
    add(*V5, 'litre-cubic-conversion', P5B, [6, 7], ['litres_cubic_cm_p5', 'cube_units_p5'],
        '1 ลิตร = 1,000 ลูกบาศก์เซนติเมตร และ 1 ลูกบาศก์เมตร = 1,000 ลิตร')
    add(*V5, 'missing-box-dimension', P5B, [9, 10], ['volume_capacity_p5'],
        'หาด้านที่ไม่รู้โดยนำปริมาตรหารด้วยผลคูณของอีกสองด้าน')
    add(*P5, 'percent-to-decimal', P5B, [11, 15, 16, 17, 18, 19, 20], ['percent_to_decimal_p5'],
        'ร้อยละ n = n/100 เขียนเป็นทศนิยมโดยเลื่อนจุดไปทางซ้ายสองตำแหน่ง')
    add(*P5, 'fraction-decimal-to-percent', P5B, [12, 13, 14])

    assert len(claims) == len(set(claims)) == 80
    assert set(claims) == {(s, n) for s in (P4A, P4B, P5A, P5B) for n in range(1, 21)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
