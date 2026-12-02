"""Preserving map for the ASMOPSS Thailand 2022 national selection papers.

Claims every question of the ป.1 paper (3538) and the ป.5 paper (3434), 30
multiple-choice items each. Competition puzzles that no set generates yet
(figure counting, cryptarithms, deductions) get their own units without
coverage, so these two papers stay at "extracted". Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-1/3538-ASMOPSS-2565-.1.pdf'
B = 'mathematics/level/primary-5/3434-ASMOPSS-2565-.5.pdf'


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
        if slug == 'problem-solving':
            # No IPST ป.5 topic holds competition puzzles yet.
            target['new_topic'] = True
        for n in numbers:
            source = {'sheet': sheet, 'item': n}
            claims.append((sheet, n))
            if source not in target['sources']:
                target['sources'].append(source)
        for k in covered:
            if 'math.' + k not in target['covered_by']:
                target['covered_by'].append('math.' + k)

    W1, C1, AD1 = (1, 'word-problems', 'โจทย์ปัญหา'), (1, 'counting', 'การนับ'), (1, 'addition', 'การบวก')
    SU1, P1 = (1, 'subtraction', 'การลบ'), (1, 'patterns', 'แบบรูป')
    S1, SO1 = (1, 'plane-shapes', 'เรขาคณิต 2 มิติ'), (1, 'solids', 'เรขาคณิต 3 มิติ')
    FS5, DA5 = (5, 'fraction-stories-batch11', 'โจทย์ปัญหาเศษส่วน'), (5, 'decimal-arithmetic', 'ทศนิยม')
    FE5, U5 = (5, 'fraction-expression-models', 'เศษส่วน'), (5, 'unitary-method', 'บัญญัติไตรยางศ์')
    DP5, PS5 = (5, 'data-presentation', 'การนำเสนอข้อมูล'), (5, 'problem-solving', 'การแก้ปัญหา')

    # 3538 (ป.1): numbers to 100, stories and puzzles, shapes and blocks.
    add(*C1, 'digit-place-value', A, [1])
    add(*W1, 'points-per-item', A, [2], [],
        'หาจำนวนข้อที่ตอบถูกจากคะแนนที่ได้และคะแนนของแต่ละข้อ')
    add(*C1, 'count-between', A, [3], ['count_between_p1'],
        'นับจำนวนที่มากกว่าจำนวนหนึ่งแต่น้อยกว่าอีกจำนวนหนึ่ง โดยไม่นับจำนวนที่เป็นขอบ')
    add(*W1, 'amount-before-using', A, [4])
    add(*W1, 'forward-add-sub-chain', A, [5])
    add(*W1, 'equalize-piles', A, [6, 8])
    add(*S1, 'polygon-corners', A, [7], ['shape_corners_p1'],
        'นับมุมของรูปหลายเหลี่ยมโดยนับจุดยอดที่ด้านสองด้านมาพบกัน')
    add(*SO1, 'hidden-cube-count', A, [9], [],
        'นับลูกบาศก์ในรูปที่ซ้อนกัน รวมลูกบาศก์ที่ถูกบังซึ่งต้องมีเพื่อรองรับหรือเชื่อมลูกอื่น')
    add(*SU1, 'missing-subtrahend', A, [10])
    add(*W1, 'group-price-max-count', A, [11], [],
        'หาจำนวนชุดที่ซื้อได้จากเงินที่มีและราคาต่อชุด แล้วคูณด้วยจำนวนชิ้นในชุด')
    add(*AD1, 'picture-groups-total', A, [12], ['add_three_numbers_p1'],
        'นับจำนวนในแต่ละรูปแล้วนำมาบวกรวมกันทีละจำนวน')
    add(*SO1, 'domino-shapes', A, [13], [],
        'ตรวจว่ารูปที่กำหนดแบ่งเป็นชิ้นสองลูกบาศก์ได้สองชิ้นหรือไม่')
    add(*P1, 'interleaved-letters', A, [14], [],
        'แยกแบบรูปที่สลับกันสองชุด (นับขึ้นจาก A และนับลงจาก Z) แล้วต่อชุดที่ถึงคิว')
    add(*S1, 'count-squares-in-figure', A, [15], [],
        'นับรูปสี่เหลี่ยมจัตุรัสทุกขนาดในรูป ทั้งรูปเล็กและรูปที่เกิดจากหลายช่องรวมกัน')
    add(*S1, 'wall-missing-bricks', A, [16], [],
        'นับช่องที่หายไปของกำแพงในแต่ละแถว แล้วแปลงเป็นจำนวนก้อนอิฐ')
    add(*W1, 'queue-total', A, [17], ['line_position_p1'],
        'จำนวนคนในแถว = คนข้างหน้า + ตัวเอง + คนข้างหลัง')
    add(*W1, 'double-plus-equation', A, [18], ['double_plus_equation_p1'],
        'นำจำนวนที่บวกเพิ่มออกจากผลลัพธ์ แล้วแบ่งครึ่งเพื่อหาค่าตัวอักษรที่บวกตัวเองสองครั้ง')
    add(*AD1, 'sum-parity', A, [19], [],
        'บอกว่าผลบวกเป็นจำนวนคู่หรือคี่จากจำนวนตัวบวกที่เป็นจำนวนคี่')
    add(*W1, 'shadow-direction', A, [20], [],
        'ดวงอาทิตย์ขึ้นทางทิศตะวันออก เงาจึงทอดไปทางตรงข้ามกับดวงอาทิตย์')
    add(*S1, 'distinct-segment-lengths', A, [21], [],
        'นับส่วนของเส้นตรงทุกคู่จุดบนเส้นเดียวกัน แล้วนับความยาวที่ไม่ซ้ำกัน')
    add(*AD1, 'missing-digit-column', A, [22], [],
        'หาเลขโดดที่หายไปในการบวกตั้งหลักโดยพิจารณาหลักหน่วยก่อนแล้วจึงหลักสิบ')
    add(*S1, 'tangram-unique-piece', A, [23], [],
        'เทียบชิ้นส่วนรูปเรขาคณิตที่ใช้ประกอบภาพสัตว์แต่ละภาพ')
    add(*SO1, 'touching-blocks', A, [24], [],
        'นับว่าบล็อกแต่ละก้อนสัมผัสบล็อกอื่นกี่ก้อนจากรูปที่ซ้อนกัน')
    add(*W1, 'overlap-circle-sums', A, [25])
    add(*W1, 'related-amount-total', A, [26], ['related_amounts_total_p1'])
    add(*W1, 'match-by-buying', A, [27], [],
        'หาผลต่างของแต่ละชนิดระหว่างสองกลุ่ม แล้วรวมผลต่างเป็นจำนวนที่ต้องซื้อเพิ่ม')
    add(*S1, 'stack-order', A, [28], [],
        'ดูว่ารูปใดถูกรูปอื่นทับ เพื่อเรียงลำดับการวางรูปจากล่างขึ้นบน')
    add(*C1, 'digit-sum-count', A, [29], ['digit_sum_count_p1'],
        'เขียนจำนวนสองหลักที่ผลบวกของเลขโดดเท่ากับที่กำหนด แล้วนับเฉพาะจำนวนที่ตรงเงื่อนไข')
    add(*W1, 'floor-chain', A, [30], ['add_sub_mixed_word_problem'],
        'หาชั้นของแต่ละคนตามลำดับ: สูงกว่าให้บวก ต่ำกว่าให้ลบ')

    # 3434 (ป.5): number puzzles, fractions and decimals, patterns, deduction.
    add(*PS5, 'remainder-of-expression', B, [1], [],
        'ดึงตัวร่วมออกมาก่อน แล้วหาเศษจากการหารโดยใช้เศษของแต่ละตัวประกอบ')
    add(*PS5, 'cryptarithm', B, [2], [],
        'หาเลขโดดที่ตัวอักษรแทนในการบวกตั้งหลัก โดยพิจารณาการทดทีละหลัก')
    add(*U5, 'cheapest-dozens-and-singles', B, [3], [],
        'ซื้อเป็นโหลให้มากที่สุดเมื่อราคาโหลถูกกว่า แล้วซื้อส่วนที่เหลือเป็นชิ้น')
    add(*FE5, 'mixed-inequality-numerator', B, [4], [],
        'รวมจำนวนคละด้านหนึ่ง แล้วหาตัวเศษที่ทำให้อสมการเป็นจริงตามเงื่อนไข')
    add(*FS5, 'whole-from-remaining', B, [5, 18], ['whole_from_part_p5', 'fraction_remaining_p5'],
        'หาเศษส่วนที่เหลือหลังใช้ไปแต่ละครั้ง แล้วหาจำนวนทั้งหมดจากส่วนที่เหลือที่รู้ค่า')
    add(*DA5, 'decimal-bracket-calculation', B, [6])
    add(*PS5, 'two-coin-types', B, [7], ['system_coins_m3'],
        'หาจำนวนเหรียญแต่ละชนิดจากจำนวนเหรียญทั้งหมดและมูลค่ารวม')
    add(*PS5, 'digit-occurrence-count', B, [8], [],
        'นับจำนวนที่มีเลขโดดที่กำหนดอยู่ด้วย แยกตามหลักโดยไม่นับซ้ำ')
    add(*PS5, 'outfit-combinations', B, [9], ['outfits_m4'],
        'จำนวนแบบการแต่งตัว = ผลคูณของจำนวนตัวเลือกแต่ละชนิด')
    add(*PS5, 'digit-relations-number', B, [10], [],
        'หาจำนวนสองหลักจากความสัมพันธ์ของเลขโดดและผลบวกของเลขโดด')
    add(*PS5, 'arithmetic-average', B, [11, 24], [],
        'หาค่าเฉลี่ยของจำนวนที่เพิ่มขึ้นเท่า ๆ กัน หรือจากค่าเฉลี่ยของแต่ละคู่')
    add(*PS5, 'figure-sequence', B, [12], [],
        'หากฎของลำดับรูปแล้วเลือกรูปถัดไป')
    add(*PS5, 'max-items-budget', B, [13], [],
        'ซื้อของที่ราคาถูกที่สุดก่อนเพื่อให้ได้จำนวนชิ้นมากที่สุดภายในงบ')
    add(*PS5, 'clock-equal-sum-regions', B, [14], [],
        'หาผลรวมของทุกจำนวนแล้วหารด้วยจำนวนส่วนที่ต้องแบ่ง')
    add(*PS5, 'even-split-ways', B, [15], [],
        'แจกแจงทุกวิธีแบ่งของลงภาชนะตามเงื่อนไขแล้วนับ')
    add(*PS5, 'growing-savings-shortfall', B, [16], [],
        'รวมเงินออมที่เพิ่มขึ้นวันละเท่า ๆ กันตลอดเดือน แล้วเทียบกับราคาที่ต้องการ')
    add(*PS5, 'claps-multiples', B, [17], [],
        'จำนวนครั้งปรบมือ = จำนวนคน + จำนวนคนที่ลำดับหารด้วย 3 ลงตัว')
    add(*DP5, 'hidden-bar-values', B, [19], [],
        'หาข้อมูลที่ถูกบังจากผลรวมและผลต่างที่กำหนด แล้วเปรียบเทียบเป็นกี่เท่า')
    add(*PS5, 'fence-posts-cost', B, [20], [],
        'หาจำนวนเสาจากความยาวรั้วและระยะห่าง แล้วหักเสาที่มีอยู่ก่อนคิดราคา')
    add(*PS5, 'triangle-count', B, [21], [],
        'นับรูปสามเหลี่ยมในรูปอย่างเป็นระบบตามจุดยอดและฐาน')
    add(*PS5, 'square-rows-pattern', B, [22], [],
        'แถวที่ n จบด้วย n × n จึงหาจำนวนแรกของแถวจากแถวก่อนหน้า')
    add(*PS5, 'letter-cycle', B, [23], [],
        'หาตำแหน่งในรอบโดยใช้เศษจากการหารด้วยความยาวของรอบ')
    add(*PS5, 'birthday-linear', B, [25], [],
        'ลองค่าเดือนที่เป็นไปได้ แล้วหาวันที่ที่ทำให้ผลรวมถูกต้อง')
    add(*PS5, 'snail-climb', B, [26], [],
        'คิดระยะที่ขึ้นได้สุทธิในแต่ละรอบ แต่รอบสุดท้ายถึงปากถังก่อนจะลื่นลง')
    add(*PS5, 'tiered-seat-revenue', B, [27], [],
        'คิดรายได้ของที่นั่งแต่ละราคา รวมกันต่อรอบ แล้วคูณด้วยจำนวนรอบ')
    add(*FS5, 'bounce-distance', B, [28], ['bounce_distance_p5'],
        'นับระยะตกครั้งแรก แล้วนับระยะกระดอนขึ้นและตกลงอย่างละครั้งจนถึงครั้งที่กระทบพื้นตามที่ถาม')
    add(*PS5, 'digit-guess-deduction', B, [29], [],
        'ใช้คำใบ้ทีละข้อตัดเลขโดดและตำแหน่งที่เป็นไปไม่ได้')
    add(*PS5, 'magic-square-centre', B, [30], [],
        'ผลรวมของแต่ละแถวเท่ากับสามเท่าของช่องกลาง จึงหาช่องกลางก่อนแล้วหาช่องที่ต้องการ')

    assert len(claims) == len(set(claims)) == 60
    assert set(claims) == {(s, n) for s in (A, B) for n in range(1, 31)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
