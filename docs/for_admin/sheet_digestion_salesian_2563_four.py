"""Preserving map for four Salesian 2/2563 finals.

Claims every question of the ป.3 word-problem final (4321: 20 items and three
fill-ins numbered 21-23), the ป.5 concept final (4686: 20 items), the ป.6
word-problem final (4867: 20 items and two fill-ins numbered 21-22) and the
ป.6 concept final (4868: 20 items). Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-3/4321-3-2563-2-3.pdf'
B = 'mathematics/level/primary-5/4686-5-2563-2-2.pdf'
C = 'mathematics/level/primary-6/4867-6-2563-2-3.pdf'
D = 'mathematics/level/primary-6/4868-6-2563-2-2.pdf'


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

    PT3, AS3 = (3, 'patterns', 'แบบรูป'), (3, 'addition-subtraction', 'การบวกและการลบ')
    MS3 = (3, 'multi-step', 'โจทย์ปัญหาระคน')
    U5, PC5, DP5 = (5, 'unitary-method', 'บัญญัติไตรยางศ์'), (5, 'percentages', 'ร้อยละ'), (5, 'data-presentation', 'การนำเสนอข้อมูล')
    R6, PC6 = (6, 'ratio-and-scale', 'อัตราส่วนและมาตราส่วน'), (6, 'percentages', 'ร้อยละ')
    PIE6 = (6, 'pie-charts', 'แผนภูมิรูปวงกลม')

    # 4321 (ป.3): number patterns, then multi-step stories and sentences.
    add(*PT3, 'constant-step-two-missing', A, [1, 21])
    add(*PT3, 'constant-step-rule', A, [2, 4, 22], ['pattern_rule_p3'],
        'บอกว่าแบบรูปเพิ่มขึ้นหรือลดลงทีละเท่าใดจากผลต่างของจำนวนที่อยู่ติดกัน')
    add(*PT3, 'constant-step-choice', A, [3], ['number_pattern_p3'],
        'เลือกแบบรูปที่เพิ่มขึ้นหรือลดลงทีละเท่า ๆ กันตามที่กำหนด')
    add(*PT3, 'pattern-kind-judgement', A, [5, 6], ['pattern_kind_choice_p3'],
        'แยกแบบรูปซ้ำออกจากแบบรูปที่เพิ่มหรือลดทีละเท่ากัน และหาแบบรูปที่มีความสัมพันธ์ต่างจากข้ออื่น')
    add(*PT3, 'repeating-nth-term', A, [7, 8], ['repeating_nth_term_p3'],
        'หาจำนวนในชุดที่ซ้ำ แล้วใช้เศษจากการหารลำดับที่ถามด้วยจำนวนในชุดเพื่อหาคำตอบ')
    add(*MS3, 'product-then-share', A, [9, 10], ['buy_then_share_p3'],
        'หาจำนวนทั้งหมดด้วยการคูณก่อน แล้วจึงหารเพื่อแบ่งหรือแลกเป็นหน่วยใหม่')
    add(*MS3, 'packs-items-price', A, [11])
    add(*MS3, 'balance-after-several', A, [12, 13])
    add(*AS3, 'large-sequential-stock', A, [14])
    add(*MS3, 'story-for-sentence', A, [15, 16, 18, 19, 20])
    add(*MS3, 'remaining-then-share', A, [17, 23], ['two_step_sentence_p3', 'buy_then_share_p3'],
        'หาส่วนที่เหลือหลังจ่ายไปก่อน แล้วจึงแบ่งให้เท่า ๆ กัน (เขียนวงเล็บรอบขั้นที่ทำก่อน)')

    # 4686 (ป.5): proportion and percent sentences, then charts and graphs.
    add(*U5, 'direct-proportion', B, [1, 2, 3, 4], ['proportion_sentence_p5'])
    add(*PC5, 'percent-expression-comparison', B, [5])
    add(*PC5, 'percent-of-amount', B, [6, 13, 14, 16])
    add(*PC5, 'fraction-decimal-to-percent', B, [7, 8])
    add(*PC5, 'principal-plus-percent', B, [9, 10])
    add(*PC5, 'find-percent-from-part', B, [11])
    add(*PC5, 'profit-rate-model', B, [12])
    add(*PC5, 'discount-loss', B, [15])
    add(*DP5, 'bar-rank', B, [17], ['bar_order_p4'],
        'อ่านค่าของแต่ละแท่งแล้วเรียงลำดับเพื่อหาแท่งที่มากเป็นอันดับที่ถาม')
    add(*DP5, 'double-bar-summary', B, [18])
    add(*DP5, 'line-graph-read', B, [19], ['line_graph_picture_p5'],
        'อ่านค่าจากกราฟเส้นที่ตำแหน่งที่ถาม')
    add(*DP5, 'line-graph-extreme', B, [20])

    # 4867 (ป.6): ratios and scale, profit, loss and interest, pie charts.
    add(*R6, 'write-ratio', C, [1, 3])
    add(*R6, 'equivalent-ratio', C, [2, 4], ['equivalent_ratio_p6'],
        'หาอัตราส่วนที่เท่ากันโดยคูณหรือหารทั้งสองจำนวนด้วยจำนวนเดียวกัน')
    add(*PC6, 'ratio-percent', C, [5])
    add(*PC6, 'percent-ratio', C, [6])
    add(*R6, 'other-part', C, [7, 10], ['ratio_other_part_p6'],
        'หาค่าของ 1 ส่วนจากปริมาณที่รู้ แล้วคูณกับจำนวนส่วนของอีกปริมาณ')
    add(*R6, 'map-scale', C, [8, 9], ['scale_to_map_p6', 'scale_to_km_p6', 'map_scale'],
        'ใช้มาตราส่วนเปลี่ยนระยะในแผนผังเป็นระยะจริง หรือระยะจริงเป็นระยะในแผนผัง')
    add(*R6, 'ratio-from-difference', C, [11], ['ratio_from_difference_p6'],
        'ผลต่างของจำนวนส่วนเท่ากับผลต่างที่โจทย์ให้ จึงหาค่าของ 1 ส่วนแล้วคูณกับส่วนที่ถาม')
    add(*PC6, 'discount-rate', C, [12], ['discount_percent_p6'],
        'หาส่วนลดเป็นบาทก่อน แล้วเทียบกับราคาที่ติดไว้เป็นร้อยละ')
    add(*PC6, 'profit-loss-percent', C, [13], ['profit_loss_p6'],
        'หากำไรหรือขาดทุนเป็นบาทจากผลต่างของราคาขายกับทุน แล้วเทียบกับทุนเป็นร้อยละ')
    add(*PC6, 'inverse-profit', C, [14])
    add(*PC6, 'resale-chain', C, [15], ['resale_chain_price_p6'],
        'คิดกำไรหรือขาดทุนทีละทอด โดยราคาขายทอดแรกเป็นทุนของทอดถัดไป')
    add(*PC6, 'interest-for-days', C, [16], ['interest_for_days_p6'],
        'คิดดอกเบี้ยต่อปีแล้วคูณด้วยจำนวนวันส่วน 365 จากนั้นบวกเงินต้น')
    add(*PC6, 'discounted-price', C, [21], ['discount'],
        'ราคาที่ต้องจ่าย = ราคาที่ติดไว้ − ส่วนลดที่เป็นร้อยละของราคาที่ติดไว้')
    add(*PIE6, 'sector-sum-difference', C, [17], ['pie_two_parts_p6'],
        'รวมจำนวนของหลายส่วนในแผนภูมิ แล้วเปรียบเทียบกับอีกส่วน')
    add(*PIE6, 'sector-amount', C, [18])
    add(*PIE6, 'sector-difference', C, [19, 20, 22])

    # 4868 (ป.6): writing ratios, percent sentences, pie charts.
    add(*R6, 'ratio-meaning', D, [1])
    add(*R6, 'write-ratio', D, [2, 4, 5, 6])
    add(*R6, 'quantity-ratio', D, [3])
    add(*R6, 'equivalent-ratio', D, [7])
    add(*PC6, 'ratio-percent', D, [8])
    add(*PC6, 'percent-ratio', D, [9])
    add(*R6, 'other-part', D, [10])
    add(*R6, 'principal-interest', D, [11])
    add(*PC6, 'two-discounts-sentence', D, [12], ['percent_part_sentence_p5', 'discount'],
        'ราคาหลังลด = (100 − ร้อยละที่ลด)/100 × ราคาเต็ม คิดแต่ละชิ้นแล้วนำมารวมกัน')
    add(*PC6, 'vat-sentence', D, [13], ['vat_p6'],
        'ราคารวมภาษี = ราคาสินค้า + ร้อยละของภาษีคูณราคาสินค้า')
    add(*PC6, 'whole-from-percent', D, [14], ['whole_from_percent_p6'],
        'ถ้าร้อยละ p ของทั้งหมดเป็น a ทั้งหมดเท่ากับ a/p × 100')
    add(*PC6, 'complement-percent-sentence', D, [15], ['percent_remainder_sentence_p5'],
        'หาร้อยละของส่วนที่เหลือด้วย 100 ลบร้อยละที่กำหนด แล้วคูณกับจำนวนทั้งหมด')
    add(*PC6, 'simple-interest', D, [16])
    add(*PIE6, 'pie-true-statement', D, [17, 18], ['pie_chart', 'pie_two_parts_p6'],
        'อ่านจำนวนของแต่ละส่วนในแผนภูมิ เปรียบเทียบ และรวมเพื่อตรวจข้อความ')
    add(*PIE6, 'sector-amount', D, [19])
    add(*PIE6, 'sector-difference', D, [20])

    expected = ({(A, n) for n in range(1, 24)} | {(B, n) for n in range(1, 21)}
                | {(C, n) for n in range(1, 23)} | {(D, n) for n in range(1, 21)})
    assert len(claims) == len(set(claims)) == len(expected) == 85
    assert set(claims) == expected
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
