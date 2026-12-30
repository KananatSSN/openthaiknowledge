"""Knowledge claims for the TEDET mathematics papers of ม.1 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ม.1 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m1.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-solids': [
        {
            'id': 'math.entrance.solids-of-revolution',
            'kind': 'concept',
            'title': 'ทรงสามมิติที่ได้จากการหมุนรูปในระนาบรอบแกน',
            'statement': 'หน้าตัดที่ตั้งฉากกับแกนหมุนเป็นวงกลมแต่ขนาดอาจต่างกัน ส่วนหน้าตัดที่มีแกนหมุนอยู่ในระนาบเป็นรูปเดิมรวมกับภาพสะท้อนข้ามแกน',
            'steps': [
                'หารัศมีจากระยะที่ห่างจากแกนหมุนและความสูงจากความยาวตามแกน',
                'แยกทรงที่ได้เป็นทรงกระบอก กรวย หรือทรงกลมแล้วหาหน้าตัดหรือปริมาตร',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-circles': [
        {
            'id': 'math.entrance.common-tangents-two-circles',
            'kind': 'concept',
            'title': 'จำนวนเส้นสัมผัสร่วมของวงกลมสองวง',
            'statement': 'วงกลมสองวงที่แยกกันมีเส้นสัมผัสร่วม 4 เส้น สัมผัสกันภายนอกมี 3 เส้น ตัดกันสองจุดมี 2 เส้น สัมผัสกันภายในมี 1 เส้น และวงหนึ่งอยู่ภายในอีกวงไม่มีเลย',
            'steps': [
                'เปรียบเทียบระยะระหว่างจุดศูนย์กลางกับผลบวกและผลต่างของรัศมี',
                'วงกลมที่รัศมีเท่ากันแต่จุดศูนย์กลางต่างกันสัมผัสกันภายในไม่ได้',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-functions': [
        {
            'id': 'math.entrance.motion-graph-reading',
            'kind': 'concept',
            'title': 'อ่านการเคลื่อนที่จากกราฟกับเวลา',
            'statement': 'กราฟระยะทางกับเวลาบอกอัตราเร็วด้วยความชัน ช่วงแนวนอนคือหยุดนิ่ง ส่วนกราฟอัตราเร็วกับเวลาที่เป็นแนวนอนคือเคลื่อนที่ด้วยอัตราเร็วคงที่',
            'steps': [
                'ดูว่าแกนตั้งเป็นระยะทางหรืออัตราเร็ว',
                'แปลความชันของแต่ละช่วงแล้วเทียบกับเหตุการณ์',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-geometry': [
        {
            'id': 'math.entrance.plot-point-coordinates',
            'kind': 'concept',
            'title': 'อ่านพิกัดของจุดบนตารางจากจุดกำเนิด',
            'statement': 'พิกัด (x, y) บอกระยะตามแนวนอนแล้วตามแนวตั้งจากจุดกำเนิด ทางขวาและด้านบนเป็นบวก ทางซ้ายและด้านล่างเป็นลบ',
            'steps': [
                'นับช่องจากแกน Y ไปถึงจุดเพื่อหา x',
                'นับช่องจากแกน X ไปถึงจุดเพื่อหา y',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-gcd-lcm': [
        {
            'id': 'math.entrance.euclid-square-cutting',
            'kind': 'concept',
            'title': 'ตัดรูปสี่เหลี่ยมผืนผ้าเป็นรูปสี่เหลี่ยมจัตุรัสที่ใหญ่ที่สุดซ้ำ ๆ',
            'statement': 'จำนวนรูปสี่เหลี่ยมจัตุรัสแต่ละขนาดคือผลหารในขั้นตอนวิธีของยุคลิด และด้านของรูปที่เล็กที่สุดคือ ห.ร.ม. ของความยาวด้านทั้งสอง',
            'steps': [
                'หารด้านยาวด้วยด้านสั้น ผลหารคือจำนวนรูปและเศษคือด้านที่เหลือ',
                'ทำซ้ำกับด้านสั้นและเศษจนเศษเป็น 0',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.number-base-codes entrance.arithmetic-pattern-term entrance.ratio-chain-parts
        entrance.fraction-of-remainder entrance.exponent-expression-square entrance.gcd-lcm-statements
        entrance.absolute-value-statements entrance.solids-of-revolution entrance.shaded-area-circles
        entrance.order-of-operations-nested entrance.venn-region-counts entrance.ratio-chain-parts
        entrance.dice-sum-probability entrance.arithmetic-pattern-term set.two-set-word
        entrance.composite-solid-surface entrance.order-of-operations-nested entrance.gcd-with-remainders
        entrance.count-triangles-figure entrance.solids-of-revolution entrance.lcm-meeting-time
        entrance.remainder-conditions entrance.exponent-laws-m2 entrance.fraction-of-remainder
        entrance.rate-over-time entrance.rational-conditions entrance.divisor-count-formula
        entrance.range-count-multiples entrance.work-rate-people entrance.number-triple-conditions''',
    '2558': '''
        entrance.range-count-multiples entrance.gcd-lcm-statements entrance.number-base-codes
        entrance.order-of-operations-nested entrance.solid-net-folding entrance.polynomial-operations
        entrance.whole-from-percent entrance.solve-linear-equation entrance.fraction-of-whole-equation
        entrance.percent-categories entrance.number-base-codes entrance.composite-squares-area
        entrance.additive-multiplicative-inverse entrance.figure-pattern-count entrance.small-integer-system
        entrance.dilution entrance.distinct-digit-numbers entrance.triangle-area-ratio entrance.defined-operation
        set.two-set-word entrance.counting-arrangements entrance.rational-conditions entrance.rate-over-time
        entrance.clock-elapsed-time entrance.inverse-variation entrance.cryptarithm-digits
        entrance.number-base-codes entrance.views-surface-area entrance.triangle-area-ratio
        entrance.row-pattern-position''',
    '2559': '''
        entrance.periodic-schedule-total entrance.compare-fraction-expressions entrance.gcd-lcm-statements
        entrance.multi-step-money entrance.latin-square-fill entrance.euclid-square-cutting
        entrance.inequality-bounds entrance.triangle-angle-sum entrance.composite-squares-area
        entrance.composite-solid-volume entrance.polygon-diagonals-angle-sum entrance.pipe-fill-rates
        entrance.solids-of-revolution entrance.pyramid-plane-sections entrance.rolling-circle-path
        entrance.common-tangents-two-circles entrance.solid-net-folding entrance.views-surface-area
        entrance.divisor-count-formula entrance.digit-condition-casework entrance.count-squares-figure
        set.two-set-word entrance.board-move-count entrance.arithmetic-sum entrance.percent-categories
        entrance.table-reading entrance.assign-names-permutation entrance.rate-over-time entrance.table-reading
        entrance.task-scheduling''',
    '2560': '''
        entrance.divisor-count-formula entrance.rate-over-time entrance.powers-evaluate entrance.table-reading
        entrance.multiplier-pattern-terms entrance.triangle-inequality entrance.logic-deduction
        entrance.arithmetic-pattern-term entrance.solve-linear-equation entrance.table-reading
        entrance.exponent-expression-square entrance.remainder-conditions entrance.gcd-spacing entrance.magic-square
        entrance.solid-lines-planes entrance.periodic-schedule-total entrance.figure-pattern-count
        entrance.count-squares-figure entrance.fraction-of-remainder entrance.heading-turns entrance.arithmetic-sum
        entrance.table-reading entrance.digit-position-sequence entrance.gcd-spacing entrance.round-robin-points
        entrance.logic-deduction entrance.inequality-bounds entrance.calendar-weekday entrance.lcm-meeting-time
        entrance.motion-graph-reading''',
    '2561': '''
        entrance.arithmetic-pattern-term entrance.ratio-chain-parts entrance.solve-linear-equation
        entrance.polynomial-operations entrance.gcd-spacing entrance.max-intersections
        entrance.plot-point-coordinates entrance.motion-graph-reading entrance.powers-of-two-measuring
        entrance.grid-path-count entrance.views-surface-area entrance.periodic-schedule-total
        entrance.exponent-laws-compare entrance.distinct-prime-factors entrance.figure-pattern-count
        entrance.coordinate-triangle-area entrance.factor-product-extremes entrance.repeating-decimal-fraction
        entrance.linear-cost-model entrance.logic-deduction entrance.clock-hands entrance.water-level-graph
        entrance.periodic-schedule-total entrance.map-colouring entrance.angle-bisection-construction
        entrance.views-surface-area entrance.number-base-codes entrance.cryptarithm-digits
        entrance.units-digit-power entrance.telescoping-fraction-sum''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ม.1 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
